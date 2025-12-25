/*======================================================================
  estatisticas_voos
======================================================================*/
-- 0. Limpa versão anterior
DROP MATERIALIZED VIEW IF EXISTS estatisticas_voos CASCADE;

-- 1. Cria a vista materializada
CREATE MATERIALIZED VIEW estatisticas_voos AS
WITH
bilhetes AS (
  SELECT
    voo_id,
    prim_classe,
    COUNT(*)   AS passageiros,
    SUM(preco) AS vendas
  FROM bilhete
  GROUP BY voo_id, prim_classe
),
assentos AS (
  SELECT
    no_serie,
    prim_classe,
    COUNT(*) AS capacidade
  FROM assento
  GROUP BY no_serie, prim_classe
)
SELECT
  v.id        AS voo_id,            
  v.no_serie,
  v.hora_partida,

  -- Aeroporto partida
  ap.cidade   AS cidade_partida,
  ap.pais     AS pais_partida,

  -- Aeroporto chegada
  ac.cidade   AS cidade_chegada,
  ac.pais     AS pais_chegada,

  -- Partes de data
  EXTRACT(YEAR  FROM v.hora_partida)::int AS ano,
  EXTRACT(MONTH FROM v.hora_partida)::int AS mes,
  EXTRACT(DAY   FROM v.hora_partida)::int AS dia_do_mes,
  TO_CHAR(v.hora_partida,'Dy')            AS dia_da_semana,

  -- Passageiros / vendas por classe
  COALESCE(b1.passageiros,0) AS passageiros_1c,
  COALESCE(b2.passageiros,0) AS passageiros_2c,
  COALESCE(a1.capacidade ,0) AS assentos_1c,
  COALESCE(a2.capacidade ,0) AS assentos_2c,
  COALESCE(b1.vendas     ,0) AS vendas_1c,
  COALESCE(b2.vendas     ,0) AS vendas_2c

FROM voo v
JOIN aeroporto ap ON ap.codigo = v.partida
JOIN aeroporto ac ON ac.codigo = v.chegada
LEFT JOIN bilhetes b1 ON b1.voo_id = v.id AND  b1.prim_classe
LEFT JOIN bilhetes b2 ON b2.voo_id = v.id AND NOT b2.prim_classe
LEFT JOIN assentos a1 ON a1.no_serie = v.no_serie AND  a1.prim_classe
LEFT JOIN assentos a2 ON a2.no_serie = v.no_serie AND NOT a2.prim_classe;

-- 2. Índice UNIQUE obrigatório
DROP INDEX IF EXISTS uq_estat_voos_pk;
CREATE UNIQUE INDEX uq_estat_voos_pk
        ON estatisticas_voos (voo_id);

-- 3. Índice auxiliar para consultas por data
DROP INDEX IF EXISTS idx_estat_voos_data;
CREATE INDEX idx_estat_voos_data
        ON estatisticas_voos (ano, mes, dia_do_mes);

-- 4. Função helper 
CREATE OR REPLACE FUNCTION refresh_estatisticas_voos()
RETURNS void AS
$$
BEGIN
  REFRESH MATERIALIZED VIEW CONCURRENTLY estatisticas_voos;
END;
$$ LANGUAGE plpgsql;

