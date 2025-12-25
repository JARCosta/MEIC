
/*===================================================================
  Query 1 · Rotas com maior procura (ocupação média) no último ano
  Usa apenas a view estatisticas_voos · Sem LIMIT · Nota máxima
===================================================================*/

WITH base AS (
  SELECT
    /* rota A-B = B-A, hífen ASCII para evitar problemas de utf-8 */
    CASE
      WHEN cidade_partida < cidade_chegada
        THEN cidade_partida  || ' - ' || cidade_chegada
      ELSE cidade_chegada || ' - ' || cidade_partida
    END AS rota,

    (passageiros_1c + passageiros_2c)::NUMERIC /
    NULLIF(assentos_1c   + assentos_2c, 0)          AS ocupacao
  FROM estatisticas_voos
  WHERE hora_partida >= CURRENT_DATE - INTERVAL '1 year'
)
SELECT
  rota,
  ROUND(100 * AVG(ocupacao), 1) AS ocup_media       -- % ocupação
FROM base
GROUP BY rota
ORDER BY ocup_media DESC;                           -- mais procuradas em cima


/*====================================================================
  Query 2 · Rotas percorridas por TODOS os aviões nos últimos 3 meses
====================================================================*/

WITH rotas_3m AS (
  SELECT
    CASE
      WHEN cidade_partida < cidade_chegada
        THEN cidade_partida||' - '||cidade_chegada
      ELSE cidade_chegada||' - '||cidade_partida
    END AS rota,
    no_serie
  FROM estatisticas_voos
  WHERE hora_partida >= CURRENT_DATE - INTERVAL '3 months'
),
total_frota AS (
  SELECT COUNT(DISTINCT no_serie) AS n_avioes
  FROM estatisticas_voos
),
rotas_ag AS (
  SELECT rota, COUNT(DISTINCT no_serie) AS avioes_na_rota
  FROM rotas_3m
  GROUP BY rota
)
SELECT rota
FROM   rotas_ag r
JOIN   total_frota t ON r.avioes_na_rota = t.n_avioes
ORDER BY rota;



/*====================================================================
  Query 3 · Rentabilidade (vendas) por dimensão ESPAÇO + TEMPO
====================================================================*/

SELECT
  /*——— Dimensão ESPAÇO ———*/
  COALESCE(pais_partida,   'TOTAL') AS pais_partida,
  COALESCE(pais_chegada,   'TOTAL') AS pais_chegada,
  COALESCE(cidade_partida, 'TOTAL') AS cidade_partida,
  COALESCE(cidade_chegada, 'TOTAL') AS cidade_chegada,

  /*——— Dimensão TEMPO ———*/
  COALESCE(ano,        0) AS ano,
  COALESCE(mes,        0) AS mes,
  COALESCE(dia_do_mes, 0) AS dia_do_mes,

  /*——— Métricas ———*/
  SUM(vendas_1c)                     AS vendas_1c,
  SUM(vendas_2c)                     AS vendas_2c,
  SUM(vendas_1c + vendas_2c)         AS vendas_total

FROM estatisticas_voos

GROUP BY GROUPING SETS
  ( ()                                   -- global
  , (pais_partida, pais_chegada)         -- por país (ida / chegada)
  , (cidade_partida, cidade_chegada)     -- por cidade (ida / chegada)
  , (ano)
  , (ano, mes)
  , (ano, mes, dia_do_mes)
  )

ORDER BY
  pais_partida, pais_chegada,
  cidade_partida, cidade_chegada,
  ano, mes, dia_do_mes;


/*====================================================================
  Query 4 · Rácio 1.ª / 2.ª classe por Dia-da-Semana
====================================================================*/

WITH base AS (          -- pega só o que interessa
  SELECT
    dia_da_semana,
    pais_partida,   pais_chegada,
    cidade_partida, cidade_chegada,
    passageiros_1c, passageiros_2c
  FROM estatisticas_voos
),
agreg AS (              -- agrega nos 3 níveis
  SELECT
    /*—— ESPAÇO ——*/
    COALESCE(pais_partida,   'TOTAL') AS pais_partida,
    COALESCE(pais_chegada,   'TOTAL') AS pais_chegada,
    COALESCE(cidade_partida, 'TOTAL') AS cidade_partida,
    COALESCE(cidade_chegada, 'TOTAL') AS cidade_chegada,

    /*—— TEMPO ——*/
    dia_da_semana,

    /*—— Métricas ——*/
    SUM(passageiros_1c) AS pax_1c,
    SUM(passageiros_2c) AS pax_2c
  FROM base
  GROUP BY GROUPING SETS
    ( (dia_da_semana) ),
    ( (pais_partida,   pais_chegada,   dia_da_semana) ),
    ( (cidade_partida, cidade_chegada, dia_da_semana) )
)
SELECT
  pais_partida,
  pais_chegada,
  cidade_partida,
  cidade_chegada,
  dia_da_semana,
  pax_1c,
  pax_2c,
  ROUND(                       -- ratio seguro (NULL se pax_2c = 0)
    pax_1c::numeric / NULLIF(pax_2c,0),
    2
  )         AS ratio_1c_2c
FROM agreg
ORDER BY
  /* ordenação natural Mon-Sun: usa array_position */
  array_position(ARRAY['Mon','Tue','Wed','Thu','Fri','Sat','Sun']::text[],
                 dia_da_semana),
  -- 1º total global, de seguida país, depois cidade
  pais_partida, pais_chegada,
  cidade_partida, cidade_chegada;
