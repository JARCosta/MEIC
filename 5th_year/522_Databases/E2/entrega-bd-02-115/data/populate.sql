/*---------------------------------------------------------------*/
/* RESET DE DADOS                                                */
/*---------------------------------------------------------------*/
DELETE FROM bilhete;
DELETE FROM venda;
DELETE FROM voo;
DELETE FROM assento;
DELETE FROM aviao;
DELETE FROM aeroporto;

/*---------------------------------------------------------------*/
/* 1. AEROPORTOS   (≥10, duas cidades com 2 aeroportos)          */
/*---------------------------------------------------------------*/
INSERT INTO aeroporto (codigo,nome,cidade,pais) VALUES
  ('LHR','Heathrow Airport'                    ,'London'    ,'United Kingdom'),
  ('LGW','Gatwick Airport'                     ,'London'    ,'United Kingdom'),
  ('CDG','Charles de Gaulle Airport'           ,'Paris'     ,'France'),
  ('ORY','Orly Airport'                        ,'Paris'     ,'France'),
  ('AMS','Schiphol Airport'                    ,'Amsterdam' ,'Netherlands'),
  ('FRA','Frankfurt Airport'                   ,'Frankfurt' ,'Germany'),
  ('BER','Berlin Brandenburg Airport'          ,'Berlin'    ,'Germany'),
  ('MAD','Adolfo Suárez Madrid-Barajas'        ,'Madrid'    ,'Spain'),
  ('BCN','Barcelona El-Prat Airport'           ,'Barcelona' ,'Spain'),
  ('LIS','Humberto Delgado Airport'            ,'Lisbon'    ,'Portugal'),
  ('FCO','Leonardo da Vinci Fiumicino'         ,'Rome'      ,'Italy'),
  ('MXP','Milan Malpensa Airport'              ,'Milan'     ,'Italy');

/*---------------------------------------------------------------*/
/* 2. AVIÕES  (≥10 aviões, ≥3 modelos)                            */
/*---------------------------------------------------------------*/
INSERT INTO aviao (no_serie,modelo) VALUES
  ('A320-001','Airbus A320-200'),
  ('A320-002','Airbus A320-200'),
  ('A320-003','Airbus A320-200'),
  ('B737-800-01','Boeing 737-800'),
  ('B737-800-02','Boeing 737-800'),
  ('B737-800-03','Boeing 737-800'),
  ('A330-300-01','Airbus A330-300'),
  ('A330-300-02','Airbus A330-300'),
  ('A330-300-03','Airbus A330-300'),
  ('E190-01','Embraer 190');

/*---------------------------------------------------------------*/
/* 3. ASSENTOS  (filas ~10 % 1.ª classe)                          */
/*---------------------------------------------------------------*/
DO $$
DECLARE
    letters TEXT[] := ARRAY['A','B','C','D','E','F'];
    p       RECORD;
    rows    INTEGER;
    fc_rows INTEGER;
    r       INTEGER;
    l       TEXT;
BEGIN
    FOR p IN SELECT * FROM aviao LOOP
        rows := CASE
                  WHEN p.modelo LIKE 'Airbus A320%'  THEN 30
                  WHEN p.modelo LIKE 'Boeing 737%'   THEN 28
                  WHEN p.modelo LIKE 'Airbus A330%'  THEN 40
                  ELSE 25               -- Embraer 190
                END;
        fc_rows := CEIL(rows*0.10);

        FOR r IN 1..rows LOOP
            FOREACH l IN ARRAY letters LOOP
                INSERT INTO assento(lugar,no_serie,prim_classe)
                VALUES (r::TEXT||l, p.no_serie, r<=fc_rows);
            END LOOP;
        END LOOP;
    END LOOP;
END $$;

/*---------------------------------------------------------------*/
/* 4. VOOS   (≥5 por dia de 2025-01-01 a 2025-07-31)              */
/*           • cada voo tem regresso direto                       */
/*           • avião pode “saltar” depois do regresso             */
/*---------------------------------------------------------------*/
DO $$
DECLARE
    airports    TEXT[] := ARRAY['LHR','LGW','CDG','ORY','AMS','FRA',
                                'BER','MAD','BCN','LIS','FCO','MXP'];
    a_cnt       INT := array_length(airports,1);
    planes      TEXT[];
    p_cnt       INT;
    d           DATE;
    i           INT;
    p           TEXT;
    dep         CHAR(3);
    arr         CHAR(3);
    t_out       TIMESTAMP;
    t_back      TIMESTAMP;
    dur         INTERVAL := '2 hours';
BEGIN
    SELECT array_agg(no_serie ORDER BY no_serie) INTO planes FROM aviao;
    p_cnt := array_length(planes,1);

    FOR d IN SELECT generate_series('2025-01-01'::DATE,'2025-07-31','1 day') LOOP
        -- 5 pares (10 voos) por dia  →  sempre ≥5/dia
        FOR i IN 0..4 LOOP
            p   := planes[((EXTRACT(doy FROM d)::INT)+i) % p_cnt + 1];
            dep := airports[((i*3 + EXTRACT(doy FROM d)::INT) % a_cnt) + 1];

            -- escolhe primeiro candidato para chegada
            arr := airports[((i*7 + EXTRACT(doy FROM d)::INT) % a_cnt) + 1];
            -- se for igual ao de partida, avança para o próximo
            IF arr = dep THEN
                arr := airports[(((i*7 + EXTRACT(doy FROM d)::INT)+1) % a_cnt) + 1];
            END IF;

            -- voo de ida
            t_out  := d + time '06:00' + (i*INTERVAL '2 hours');
            INSERT INTO voo(no_serie,hora_partida,hora_chegada,partida,chegada)
            VALUES (p, t_out, t_out+dur, dep, arr);

            -- voo de volta (mesmo avião, seguido)
            t_back := t_out + dur + INTERVAL '1 hour';
            INSERT INTO voo(no_serie,hora_partida,hora_chegada,partida,chegada)
            VALUES (p, t_back, t_back+dur, arr, dep);
        END LOOP;
    END LOOP;
END $$;

/*---------------------------------------------------------------*/
/* 5. VENDAS (≥10 000)  &  BILHETES (≥30 000)                     */
/*    • 30 bilhetes / voo  (≈31 800)                             */
/*    • 10 vendas / voo  (≈10 600)                               */
/*    • assento atribuído já no ato da venda                     */
/*---------------------------------------------------------------*/
DO $$
DECLARE
    fl          RECORD;
    seats_1c    TEXT[];
    seats_2c    TEXT[];
    i_sale      INT;
    sale_id     INT;
    i_ticket    INT;
    ix_1c       INT;
    ix_2c       INT;
    seat_use    TEXT;
    nif         CHAR(9);
BEGIN
    FOR fl IN SELECT * FROM voo LOOP
        SELECT array_agg(lugar ORDER BY lugar) FILTER (WHERE prim_classe),
               array_agg(lugar ORDER BY lugar) FILTER (WHERE NOT prim_classe)
          INTO seats_1c, seats_2c
          FROM assento
         WHERE no_serie = fl.no_serie;

        ix_1c := 1;
        ix_2c := 1;

        -- 10 vendas x 3 bilhetes = 30 bilhetes por voo
        FOR i_sale IN 1..10 LOOP
            -- cria venda
            nif := LPAD((floor(random()*9e8 + 1e8))::INT::TEXT,9,'0');
            INSERT INTO venda(nif_cliente,balcao,hora)
            VALUES (nif, fl.partida, fl.hora_partida - (random()*INTERVAL '90 days'))
            RETURNING codigo_reserva INTO sale_id;

            -- 1.º bilhete sempre 1ª classe nas 4 primeiras vendas
            FOR i_ticket IN 1..3 LOOP
                IF (i_sale <= 4 AND i_ticket = 1) THEN
                    seat_use := seats_1c[ix_1c];   ix_1c := ix_1c+1;
                    INSERT INTO bilhete(voo_id,codigo_reserva,nome_passegeiro,
                                        preco,prim_classe,lugar,no_serie)
                    VALUES (fl.id,sale_id,'Passageiro '||fl.id||'-'||sale_id||'-'||i_ticket,
                            350.00,TRUE ,seat_use,fl.no_serie);
                ELSE
                    seat_use := seats_2c[ix_2c];   ix_2c := ix_2c+1;
                    INSERT INTO bilhete(voo_id,codigo_reserva,nome_passegeiro,
                                        preco,prim_classe,lugar,no_serie)
                    VALUES (fl.id,sale_id,'Passageiro '||fl.id||'-'||sale_id||'-'||i_ticket,
                            150.00,FALSE,seat_use,fl.no_serie);
                END IF;
            END LOOP;
        END LOOP;
    END LOOP;
END $$;
