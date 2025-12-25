/*======================================================================
  restrictions.sql  –  Regras de Integridade da BD «aviacao»
======================================================================*/
SET search_path = public;
/*----------------------------------------------------------------------
  RI-1  Classe do bilhete = classe do assento
       + assento pertence ao mesmo avião do voo
----------------------------------------------------------------------*/
DROP TRIGGER  IF EXISTS trg_ri1 ON bilhete;
DROP FUNCTION IF EXISTS fn_ri1_checkin();

CREATE FUNCTION fn_ri1_checkin()
RETURNS TRIGGER AS $$
DECLARE
    rec_ass assento;
    rec_voo voo;
BEGIN
    IF NEW.lugar IS NULL OR NEW.no_serie IS NULL THEN
        RETURN NEW;
    END IF;

    IF TG_OP = 'INSERT'
       OR NEW.lugar       IS DISTINCT FROM OLD.lugar
       OR NEW.no_serie    IS DISTINCT FROM OLD.no_serie
       OR NEW.prim_classe IS DISTINCT FROM OLD.prim_classe
       OR NEW.voo_id      IS DISTINCT FROM OLD.voo_id THEN

        /* 1) Assento tem de existir */
        SELECT * INTO rec_ass
          FROM assento
         WHERE lugar    = NEW.lugar
           AND no_serie = NEW.no_serie;
        IF NOT FOUND THEN
            RAISE EXCEPTION
              'Assento %/% não existe', NEW.lugar, NEW.no_serie;
        END IF;

        /* 2) Classe do assento = classe do bilhete */
        IF rec_ass.prim_classe IS DISTINCT FROM NEW.prim_classe THEN
            RAISE EXCEPTION
              'Classe do bilhete (%) ≠ classe do assento (%)',
              NEW.prim_classe, rec_ass.prim_classe;
        END IF;

        /* 3) Assento pertence ao avião do voo */
        SELECT * INTO rec_voo FROM voo WHERE id = NEW.voo_id;
        IF rec_voo.no_serie IS DISTINCT FROM NEW.no_serie THEN
            RAISE EXCEPTION
              'Assento pertence ao avião %, mas o voo usa %',
              NEW.no_serie, rec_voo.no_serie;
        END IF;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_ri1
BEFORE INSERT OR UPDATE ON bilhete
FOR EACH ROW
EXECUTE FUNCTION fn_ri1_checkin();

/*----------------------------------------------------------------------
  RI-2  Capacidade não excedida por classe
----------------------------------------------------------------------*/
DROP TRIGGER  IF EXISTS trg_ri2 ON bilhete;
DROP FUNCTION IF EXISTS fn_ri2_capacidade();

CREATE FUNCTION fn_ri2_capacidade()
RETURNS TRIGGER AS $$
DECLARE
    v_cap INT;
    v_tot INT;
BEGIN
    IF TG_OP = 'INSERT'
       OR NEW.voo_id      IS DISTINCT FROM OLD.voo_id
       OR NEW.prim_classe IS DISTINCT FROM OLD.prim_classe THEN

        /* Capacidade desta classe no avião do voo */
        SELECT COUNT(*) INTO v_cap
          FROM assento a
          JOIN voo v ON v.no_serie = a.no_serie
         WHERE v.id          = NEW.voo_id
           AND a.prim_classe = NEW.prim_classe;

        /* Bilhetes já emitidos */
        SELECT COUNT(*) INTO v_tot
          FROM bilhete b
         WHERE b.voo_id      = NEW.voo_id
           AND b.prim_classe = NEW.prim_classe
           AND (TG_OP = 'INSERT' OR b.id <> OLD.id);

        IF v_tot + 1 > v_cap THEN
            RAISE EXCEPTION
              'Capacidade excedida no voo %, classe %: % / % bilhetes',
              NEW.voo_id, NEW.prim_classe, v_tot + 1, v_cap;
        END IF;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_ri2
BEFORE INSERT OR UPDATE ON bilhete
FOR EACH ROW
EXECUTE FUNCTION fn_ri2_capacidade();

/*----------------------------------------------------------------------
  RI-3A  Hora da venda tem de ser anterior à hora de partida (bilhete)  
----------------------------------------------------------------------*/
DROP TRIGGER  IF EXISTS trg_ri3_b ON bilhete;
DROP FUNCTION IF EXISTS fn_ri3_bilhete();

CREATE FUNCTION fn_ri3_bilhete()
RETURNS TRIGGER AS $$
DECLARE
    v_hora_venda   TIMESTAMP;
    v_hora_partida TIMESTAMP;
BEGIN
    IF TG_OP = 'INSERT'
       OR NEW.voo_id         IS DISTINCT FROM OLD.voo_id
       OR NEW.codigo_reserva IS DISTINCT FROM OLD.codigo_reserva THEN

        SELECT hora          INTO v_hora_venda
          FROM venda WHERE codigo_reserva = NEW.codigo_reserva;

        SELECT hora_partida  INTO v_hora_partida
          FROM voo WHERE id = NEW.voo_id;

        IF v_hora_venda >= v_hora_partida THEN
            RAISE EXCEPTION
              'Hora da venda (%) ≥ hora de partida (%) do voo %',
              v_hora_venda, v_hora_partida, NEW.voo_id;
        END IF;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_ri3_b
BEFORE INSERT OR UPDATE ON bilhete
FOR EACH ROW
EXECUTE FUNCTION fn_ri3_bilhete();

/*----------------------------------------------------------------------
  RI-3B  Hora da venda não pode ser alterada para depois do voo  
----------------------------------------------------------------------*/
DROP TRIGGER  IF EXISTS trg_ri3_v ON venda;
DROP FUNCTION IF EXISTS fn_ri3_venda();

CREATE FUNCTION fn_ri3_venda()
RETURNS TRIGGER AS $$
DECLARE
    v_rec RECORD;
BEGIN
    IF NEW.hora IS DISTINCT FROM OLD.hora THEN
        FOR v_rec IN
            SELECT v.id, v.hora_partida
              FROM bilhete b
              JOIN voo v ON v.id = b.voo_id
             WHERE b.codigo_reserva = NEW.codigo_reserva
        LOOP
            IF NEW.hora >= v_rec.hora_partida THEN
                RAISE EXCEPTION
                  'Nova hora da venda (%) ≥ partida (%) do voo %',
                  NEW.hora, v_rec.hora_partida, v_rec.id;
            END IF;
        END LOOP;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_ri3_v
BEFORE UPDATE ON venda
FOR EACH ROW
EXECUTE FUNCTION fn_ri3_venda();
