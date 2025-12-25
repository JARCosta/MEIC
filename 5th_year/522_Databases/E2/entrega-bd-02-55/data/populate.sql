\set ON_ERROR_STOP on
SET client_encoding = 'UTF8';
SET search_path     = public;

/*───────────────────────────────────────────────────────────────
  0) LIMPAR DADOS (preserva o esquema)
────────────────────────────────────────────────────────────────*/
TRUNCATE TABLE
  bilhete, venda, voo, assento, aviao, aeroporto
RESTART IDENTITY CASCADE;

/*───────────────────────────────────────────────────────────────
  1) AEROPORTOS – 12 hubs europeus
────────────────────────────────────────────────────────────────*/
INSERT INTO aeroporto VALUES
  ('LHR','Heathrow'          ,'London'     ,'United Kingdom'),
  ('CDG','Charles de Gaulle' ,'Paris'      ,'France'),
  ('BCN','El Prat'           ,'Barcelona'  ,'Spain'),
  ('FRA','Frankfurt Main'    ,'Frankfurt'  ,'Germany'),
  ('ATH','Eleftherios Veniz.' ,'Athens'    ,'Greece'),
  ('DUB','Dublin Airport'    ,'Dublin'     ,'Ireland'),
  ('VIE','Vienna Intl'       ,'Vienna'     ,'Austria'),
  ('ZAG','Franjo Tudman'     ,'Zagreb'     ,'Croatia'),
  ('OSL','Gardermoen'        ,'Oslo'       ,'Norway'),
  ('HEL','Vantaa'            ,'Helsinki'   ,'Finland'),
  ('BER','Brandenburg'       ,'Berlin'     ,'Germany'),
  ('LIS','Humberto Delgado'  ,'Lisbon'     ,'Portugal');

/*───────────────────────────────────────────────────────────────
  2) AVIÕES – 10 aparelhos, 3 modelos
────────────────────────────────────────────────────────────────*/
INSERT INTO aviao VALUES
  ('A32N-21','Airbus A320-200'),
  ('A32N-22','Airbus A320-200'),
  ('A32N-23','Airbus A320-200'),
  ('B73H-11','Boeing 737-800'),
  ('B73H-12','Boeing 737-800'),
  ('B73H-13','Boeing 737-800'),
  ('B73H-14','Boeing 737-800'),
  ('E190-31','Embraer E190'),
  ('E190-32','Embraer E190'),
  ('E190-33','Embraer E190');


/*───────────────────────────────────────────────────────────────
  3) ASSENTOS – gerados dinamicamente
────────────────────────────────────────────────────────────────*/
DO $$
DECLARE
    rec_av    aviao%ROWTYPE;
    fila      INT;
    lugar_chr CHAR(1);
    filas_tot INT;
    limite_fc INT;
    letras6   CHAR[] := ARRAY['A','B','C','D','E','F'];
    letras4   CHAR[] := ARRAY['A','B','C','D'];
BEGIN
  FOR rec_av IN SELECT * FROM aviao LOOP
    filas_tot := CASE WHEN rec_av.modelo ILIKE 'Boeing%' OR rec_av.modelo ILIKE 'Airbus%' THEN 30 ELSE 25 END;
    limite_fc := CEIL(filas_tot * 0.10);

    FOR fila IN 1..filas_tot LOOP
      FOR lugar_chr IN SELECT UNNEST(CASE WHEN filas_tot=30 THEN letras6 ELSE letras4 END) LOOP
        INSERT INTO assento VALUES
          (LPAD(fila::TEXT,2,'0')||lugar_chr,
           rec_av.no_serie,
           fila <= limite_fc);
      END LOOP;
    END LOOP;
  END LOOP;
END$$;

/*───────────────────────────────────────────────────────────────
  4) PLANO FIXO DE ROTAS
────────────────────────────────────────────────────────────────*/
DROP TABLE IF EXISTS plano_rotas;
CREATE TEMP TABLE plano_rotas(
    serie   TEXT,
    orig    CHAR(3),
    dest    CHAR(3),
    am_dep  TIME,   am_arr  TIME,
    pm_dep  TIME,   pm_arr  TIME
);

INSERT INTO plano_rotas VALUES
  ('B73H-11','LHR','CDG','06:10','07:40','14:15','15:45'),
  ('B73H-12','CDG','LHR','06:25','07:55','14:30','16:00'),
  ('B73H-13','FRA','VIE','07:05','08:20','15:05','16:20'),
  ('B73H-14','VIE','FRA','07:20','08:35','15:20','16:35'),

  ('A32N-21','BCN','ATH','06:00','09:00','14:00','17:00'),
  ('A32N-22','ATH','BCN','06:30','09:30','14:30','17:30'),
  ('A32N-23','DUB','ZAG','07:00','10:00','15:00','18:00'),

  ('E190-31','ZAG','DUB','07:20','10:20','15:20','18:20'),
  ('E190-32','OSL','HEL','06:40','08:10','14:40','16:10'),
  ('E190-33','HEL','OSL','06:55','08:25','14:55','16:25');



/*───────────────────────────────────────────────────────────────
  5) VOOS REGULARES (~24 000) – AM + PM
────────────────────────────────────────────────────────────────*/

DO $$
DECLARE
    dia         DATE;
    rota        plano_rotas%ROWTYPE;
    turno       INT;            -- 0 = manhã | 1 = tarde
    desloc      INTERVAL;
BEGIN
    FOR dia IN SELECT generate_series('2025-01-01'::date,
                                  '2025-07-31'::date,
                                  INTERVAL '1 day') LOOP

    FOR rota IN SELECT * FROM plano_rotas LOOP
      FOR turno IN 0..1 LOOP
        desloc := turno * INTERVAL '12 hours';

        /* ida (am / pm) */
        INSERT INTO voo(no_serie,hora_partida,hora_chegada,partida,chegada)
        VALUES (rota.serie, dia + rota.am_dep + desloc, dia + rota.am_arr + desloc, rota.orig, rota.dest)
        ON CONFLICT ON CONSTRAINT voo_no_serie_hora_partida_key DO NOTHING;

        INSERT INTO voo(no_serie,hora_partida,hora_chegada,partida,chegada)
        VALUES (rota.serie, dia + rota.pm_dep + desloc, dia + rota.pm_arr + desloc, rota.orig, rota.dest)
        ON CONFLICT ON CONSTRAINT voo_no_serie_hora_partida_key DO NOTHING;

        /* volta (dia +1) */
        INSERT INTO voo(no_serie,hora_partida,hora_chegada,partida,chegada)
        VALUES (rota.serie, dia + rota.am_dep + desloc + INTERVAL '1 day',
                dia + rota.am_arr + desloc + INTERVAL '1 day', rota.dest, rota.orig)
        ON CONFLICT ON CONSTRAINT voo_no_serie_hora_partida_key DO NOTHING;

        INSERT INTO voo(no_serie,hora_partida,hora_chegada,partida,chegada)
        VALUES (rota.serie, dia + rota.pm_dep + desloc + INTERVAL '1 day',
                dia + rota.pm_arr + desloc + INTERVAL '1 day', rota.dest, rota.orig)
        ON CONFLICT ON CONSTRAINT voo_no_serie_hora_partida_key DO NOTHING;
      END LOOP;
    END LOOP;
  END LOOP;
END$$;

/*───────────────────────────────────────────────────────────────
  5) VOOS DE MANUTENÇÃO – LIS ↔ OSL, p/ Query 2
────────────────────────────────────────────────────────────────*/

DO $$
DECLARE
    av       aviao.no_serie%TYPE;
    idx      INT := 0;
    base_d   DATE := CURRENT_DATE - INTERVAL '2 months';
    t1 CONSTANT TIME := '06:00';
    t2 CONSTANT TIME := '08:00';
BEGIN
  FOR av IN SELECT no_serie FROM aviao ORDER BY no_serie LOOP
    INSERT INTO voo(no_serie,hora_partida,hora_chegada,partida,chegada)
    VALUES (av, base_d + t1 + idx*INTERVAL '2 min',
            base_d + t1 + idx*INTERVAL '2 min' + INTERVAL '1 hour',
            'LIS','OSL')
    ON CONFLICT DO NOTHING;

    INSERT INTO voo(no_serie,hora_partida,hora_chegada,partida,chegada)
    VALUES (av, base_d + t2 + idx*INTERVAL '2 min',
            base_d + t2 + idx*INTERVAL '2 min' + INTERVAL '1 hour',
            'OSL','LIS')
    ON CONFLICT DO NOTHING;

    idx := idx + 1;
  END LOOP;
END$$;

/*───────────────────────────────────────────────────────────────
  6) VENDAS (~10 600) & BILHETES (~32 000)
────────────────────────────────────────────────────────────────*/
DO $$
DECLARE
    rec_voo      RECORD;
    vend_id      INT;
    ass_fc       TEXT[];
    ass_eco      TEXT[];
    extras       INT;
    pos          INT;
BEGIN
  FOR rec_voo IN SELECT id, no_serie, partida, hora_partida FROM voo LOOP
    /* cria venda */
    INSERT INTO venda(nif_cliente, balcao, hora)
    VALUES (LPAD((RANDOM()*1e9)::INT::TEXT,9,'0'),
            rec_voo.partida,
            rec_voo.hora_partida - INTERVAL '30 days' + RANDOM()*INTERVAL '10 days')
    RETURNING codigo_reserva INTO vend_id;

    /* lista curta de lugares 1ª / 2ª – suficiente p/ amostra */
    ass_fc  := ARRAY(SELECT lugar FROM assento WHERE no_serie = rec_voo.no_serie AND prim_classe LIMIT 4);
    ass_eco := ARRAY(SELECT lugar FROM assento WHERE no_serie = rec_voo.no_serie AND NOT prim_classe LIMIT 26);

    /* pelo menos 1 bilhete por classe */
    INSERT INTO bilhete(voo_id,codigo_reserva,nome_passegeiro,preco,prim_classe,lugar,no_serie)
    VALUES (rec_voo.id,vend_id,'Prime Pax',400,TRUE ,ass_fc [1],rec_voo.no_serie),
           (rec_voo.id,vend_id,'Eco Pax'  ,120,FALSE,ass_eco[1],rec_voo.no_serie);

    /* 1-3 extra */
    extras := 1 + FLOOR(RANDOM()*3);
    pos    := 1;
    WHILE extras > 0 LOOP
      IF RANDOM() < 0.3 THEN
        INSERT INTO bilhete VALUES
          (DEFAULT,rec_voo.id,vend_id,'Extra 1C '||pos,350,TRUE ,
           ass_fc [1+pos%ARRAY_LENGTH(ass_fc ,1)],rec_voo.no_serie);
      ELSE
        INSERT INTO bilhete VALUES
          (DEFAULT,rec_voo.id,vend_id,'Extra 2C '||pos,100,FALSE,
           ass_eco[1+pos%ARRAY_LENGTH(ass_eco,1)],rec_voo.no_serie);
      END IF;
      pos    := pos + 1;
      extras := extras - 1;
    END LOOP;
  END LOOP;
END$$;

/*───────────────────────────────────────────────────────────────
  7) CHECK-IN retroactivo p/ voos já concluídos
────────────────────────────────────────────────────────────────*/
UPDATE bilhete b
SET  lugar = COALESCE(lugar,'XX')
FROM voo v
WHERE v.id = b.voo_id
  AND v.hora_partida < NOW()
  AND b.lugar IS NULL;

/*───────────────────────────────────────────────────────────────
  8) CONTAGEM FINAL + ANALYZE
────────────────────────────────────────────────────────────────*/
SELECT 'aeroporto' AS tabela, COUNT(*) FROM aeroporto UNION ALL
SELECT 'aviao'    , COUNT(*) FROM aviao     UNION ALL
SELECT 'assento'  , COUNT(*) FROM assento   UNION ALL
SELECT 'voo'      , COUNT(*) FROM voo       UNION ALL
SELECT 'venda'    , COUNT(*) FROM venda     UNION ALL
SELECT 'bilhete'  , COUNT(*) FROM bilhete;
ANALYZE;
