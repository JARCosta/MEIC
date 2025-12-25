/*--------------------------------------------------------------------
  indexes.sql  ·  Índices para a MV estatisticas_voos
--------------------------------------------------------------------*/

-- 1) Tempo + Espaço  ——  acelera Query 3 & 4
DROP INDEX IF EXISTS idx_estat_voos_data_espaco;
CREATE INDEX CONCURRENTLY idx_estat_voos_data_espaco
    ON estatisticas_voos (ano, mes, dia_do_mes,
                          cidade_partida, cidade_chegada);

-- 2) Série + data/hora + rota  ——  acelera Query 2
DROP INDEX IF EXISTS idx_estat_voos_aviao_rotas;
CREATE INDEX CONCURRENTLY idx_estat_voos_aviao_rotas
    ON estatisticas_voos (no_serie, hora_partida,
                          cidade_partida, cidade_chegada);

-- 3) Pesquisa directa por voo
DROP INDEX IF EXISTS idx_estat_voos_id;
CREATE INDEX CONCURRENTLY idx_estat_voos_id
    ON estatisticas_voos (voo_id);

--atualiza estatísticas do planner
VACUUM ANALYZE estatisticas_voos;
