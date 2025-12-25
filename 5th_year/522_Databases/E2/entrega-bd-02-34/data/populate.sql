-- populate.sql
\copy aeroporto FROM 'aeroporto.txt' DELIMITER ',' CSV HEADER;
\copy aviao FROM 'aviao.txt' DELIMITER ',' CSV HEADER;
\copy assento FROM 'assento.txt' DELIMITER ',' CSV HEADER;
\copy voo FROM 'voo.txt' DELIMITER ',' CSV HEADER;
\copy venda FROM 'venda.txt' DELIMITER ',' CSV HEADER;
\copy bilhete (voo_id, codigo_reserva, nome_passegeiro, preco, prim_classe, lugar, no_serie) FROM 'bilhete.txt' DELIMITER ',' CSV HEADER;

-- Reset sequences
SELECT setval('voo_id_seq', (SELECT MAX(id) FROM voo));
SELECT setval('venda_codigo_reserva_seq', (SELECT MAX(codigo_reserva) FROM venda));
SELECT setval('bilhete_id_seq', (SELECT MAX(id) FROM bilhete));
