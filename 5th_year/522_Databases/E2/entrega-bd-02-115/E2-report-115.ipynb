{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "19b43aee-c23f-4ef7-8547-9c309b2dbecb",
   "metadata": {},
   "source": [
    "# Projeto de Bases de Dados - Parte 2\n",
    "\n",
    "### Grupo 115\n",
    "<dl>\n",
    "    <dt>7HH horas (33.4%)</dt>\n",
    "    <dd>ist1110317 António Dionísio </dd>\n",
    "    <dt>7HH horas (33.3%)</dt>\n",
    "    <dd>ist1109992 David Antunes</dd>\n",
    "    <dt>7HH horas (33.3%)</dt>\n",
    "    <dd>ist1114986 Martim Santos</dd>\n",
    "<dl>"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a6545a02-adea-4c57-b704-cfa1f6253e4b",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%load_ext sql\n",
    "%config SqlMagic.displaycon = 0\n",
    "%config SqlMagic.displaylimit = 100\n",
    "%sql postgresql+psycopg://postgres:postgres@postgres/postgres"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "76eab1e8-8d6a-41e3-b242-553a7f14ba84",
   "metadata": {
    "tags": []
   },
   "source": [
    "## 0. Carregamento da Base de Dados\n",
    "\n",
    "Crie a base de dados “Aviacao” no PostgreSQL e execute os comandos para criação das tabelas desta base de dados apresentados no ficheiro “aviacao.sql”"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9772880f-58f0-46c8-9670-737390210bb4",
   "metadata": {
    "tags": []
   },
   "source": [
    "## 1. Restrições de Integridade [3 valores]\n",
    "\n",
    "Implemente na base de dados “Aviacao” as seguintes restrições de integridade, podendo recorrer a Triggers caso estritamente necessário:"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a0a92dd6-9093-4f4e-addf-591d83c466b3",
   "metadata": {},
   "source": [
    "(RI-1) Aquando do check-in (i.e. quando se define o assento em bilhete) a classe do bilhete tem de corresponder à classe do assento e o aviao do assento tem de corresponder ao aviao do voo"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c422052c-0463-46ae-9be1-b6f6ed19d2b9",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%%sql\n",
    "-- (RI-1)\n",
    "CREATE OR REPLACE FUNCTION trg_ri1_checkin_integrity()\n",
    "RETURNS TRIGGER AS\n",
    "$$\n",
    "DECLARE\n",
    "    seat_class   BOOLEAN;\n",
    "    seat_plane   VARCHAR(80);\n",
    "    flight_plane VARCHAR(80);\n",
    "BEGIN\n",
    "    IF NEW.lugar IS NULL THEN\n",
    "        RETURN NEW;\n",
    "    END IF;\n",
    "\n",
    "    SELECT prim_classe, no_serie\n",
    "      INTO seat_class, seat_plane\n",
    "      FROM assento\n",
    "     WHERE lugar = NEW.lugar\n",
    "       AND no_serie = NEW.no_serie;\n",
    "\n",
    "    IF NOT FOUND THEN\n",
    "        RAISE EXCEPTION 'Assento % em avião % não existe.', NEW.lugar, NEW.no_serie;\n",
    "    END IF;\n",
    "\n",
    "    IF seat_class IS DISTINCT FROM NEW.prim_classe THEN\n",
    "        RAISE EXCEPTION 'Classe do bilhete não corresponde à classe do assento.';\n",
    "    END IF;\n",
    "\n",
    "    SELECT no_serie\n",
    "      INTO flight_plane\n",
    "      FROM voo\n",
    "     WHERE id = NEW.voo_id;\n",
    "\n",
    "    IF NOT FOUND THEN\n",
    "        RAISE EXCEPTION 'Voo com id % não existe.', NEW.voo_id;\n",
    "    END IF;\n",
    "\n",
    "    IF seat_plane IS DISTINCT FROM flight_plane THEN\n",
    "        RAISE EXCEPTION 'Avião do assento não corresponde ao avião do voo.';\n",
    "    END IF;\n",
    "\n",
    "    RETURN NEW;\n",
    "END;\n",
    "$$ LANGUAGE plpgsql;\n",
    "\n",
    "DROP TRIGGER IF EXISTS checkin_integrity_ri1 ON bilhete;\n",
    "\n",
    "CREATE TRIGGER checkin_integrity_ri1\n",
    "BEFORE INSERT OR UPDATE OF lugar, no_serie\n",
    "ON bilhete\n",
    "FOR EACH ROW\n",
    "EXECUTE FUNCTION trg_ri1_checkin_integrity();"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "e99193b5-fd48-4601-a226-34432074af53",
   "metadata": {},
   "source": [
    "(RI-2) O número de bilhetes de cada classe vendidos para cada voo não pode exceder a capacidade (i.e., número de assentos) do avião para essa classe"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "188ec396-6e55-4fd3-b436-dcafe454f677",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%%sql\n",
    "-- (RI-2)\n",
    "CREATE OR REPLACE FUNCTION trg_ri2_capacity_limit()\n",
    "RETURNS TRIGGER AS\n",
    "$$\n",
    "DECLARE\n",
    "    flight_plane VARCHAR(80);\n",
    "    capacity     INTEGER;\n",
    "    sold         INTEGER;\n",
    "BEGIN\n",
    "    \n",
    "    IF NEW.voo_id IS NULL THEN\n",
    "        RETURN NEW;\n",
    "    END IF;\n",
    "\n",
    "    IF TG_OP = 'UPDATE'\n",
    "       AND OLD.voo_id     = NEW.voo_id\n",
    "       AND OLD.prim_classe = NEW.prim_classe THEN\n",
    "        RETURN NEW;\n",
    "    END IF;\n",
    "\n",
    "    \n",
    "    SELECT no_serie INTO STRICT flight_plane\n",
    "      FROM voo\n",
    "     WHERE id = NEW.voo_id;\n",
    "\n",
    "    \n",
    "    SELECT COUNT(*) INTO capacity\n",
    "      FROM assento\n",
    "     WHERE no_serie   = flight_plane\n",
    "       AND prim_classe = NEW.prim_classe;\n",
    "    \n",
    "    IF TG_OP = 'UPDATE' THEN\n",
    "        SELECT COUNT(*) INTO sold\n",
    "          FROM bilhete\n",
    "         WHERE voo_id      = NEW.voo_id\n",
    "           AND prim_classe = NEW.prim_classe\n",
    "           AND id          <> OLD.id;\n",
    "    ELSE\n",
    "        SELECT COUNT(*) INTO sold\n",
    "          FROM bilhete\n",
    "         WHERE voo_id      = NEW.voo_id\n",
    "           AND prim_classe = NEW.prim_classe;\n",
    "    END IF;\n",
    "\n",
    "    IF sold + 1 > capacity THEN\n",
    "        RAISE EXCEPTION\n",
    "            'Capacidade excedida: existem % bilhetes de %ª classe para o voo %, mas o avião só tem % assentos dessa classe.',\n",
    "            sold, CASE WHEN NEW.prim_classe THEN 1 ELSE 2 END, NEW.voo_id, capacity;\n",
    "    END IF;\n",
    "\n",
    "    RETURN NEW;\n",
    "END;\n",
    "$$ LANGUAGE plpgsql;\n",
    "\n",
    "\n",
    "DROP TRIGGER IF EXISTS capacity_limit_ri2 ON bilhete;\n",
    "\n",
    "CREATE TRIGGER capacity_limit_ri2\n",
    "BEFORE INSERT OR UPDATE OF voo_id, prim_classe\n",
    "ON bilhete\n",
    "FOR EACH ROW\n",
    "EXECUTE FUNCTION trg_ri2_capacity_limit();"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "7e659751-bbd0-475a-b36e-8d40d7d58a54",
   "metadata": {},
   "source": [
    "(RI-3) A hora da venda tem de ser anterior à hora de partida de todos os voos para os quais foram comprados bilhetes na venda"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f2993b94-77a8-4b09-b522-f39021c55131",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%%sql\n",
    "-- (RI-3)\n",
    "CREATE OR REPLACE FUNCTION trg_ri3_sale_before_departure()\n",
    "RETURNS TRIGGER AS\n",
    "$$\n",
    "DECLARE\n",
    "    sale_time      TIMESTAMP;\n",
    "    departure_time TIMESTAMP;\n",
    "BEGIN\n",
    "    \n",
    "    IF NEW.codigo_reserva IS NULL OR NEW.voo_id IS NULL THEN\n",
    "        RETURN NEW;\n",
    "    END IF;\n",
    "\n",
    "    IF TG_OP = 'UPDATE'\n",
    "       AND OLD.codigo_reserva = NEW.codigo_reserva\n",
    "       AND OLD.voo_id         = NEW.voo_id THEN\n",
    "        RETURN NEW;\n",
    "    END IF;\n",
    "\n",
    "    \n",
    "    SELECT hora INTO STRICT sale_time\n",
    "      FROM venda\n",
    "     WHERE codigo_reserva = NEW.codigo_reserva;\n",
    "\n",
    "    \n",
    "    SELECT hora_partida INTO STRICT departure_time\n",
    "      FROM voo\n",
    "     WHERE id = NEW.voo_id;\n",
    "\n",
    "    IF sale_time >= departure_time THEN\n",
    "        RAISE EXCEPTION\n",
    "            'Hora da venda (%) não é anterior à hora de partida do voo (%).',\n",
    "            sale_time, departure_time;\n",
    "    END IF;\n",
    "\n",
    "    RETURN NEW;\n",
    "END;\n",
    "$$ LANGUAGE plpgsql;\n",
    "\n",
    "DROP TRIGGER IF EXISTS sale_before_departure_ri3 ON bilhete;\n",
    "\n",
    "CREATE TRIGGER sale_before_departure_ri3\n",
    "BEFORE INSERT OR UPDATE OF codigo_reserva, voo_id\n",
    "ON bilhete\n",
    "FOR EACH ROW\n",
    "EXECUTE FUNCTION trg_ri3_sale_before_departure();"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "f2bc09cf-3927-4fcf-8412-53dafd113b9c",
   "metadata": {
    "tags": []
   },
   "source": [
    "## 2. Preenchimento da Base de Dados [2 valores]\n",
    "\n",
    "Preencha todas as tabelas da base de dados de forma consistente (após execução do ponto anterior) com os seguintes requisitos adicionais de cobertura:\n",
    "- ≥10 aeroportos internacionais (reais) localizados na Europa, com pelo menos 2 cidades tendo 2 aeroportos\n",
    "- ≥10 aviões de ≥3 modelos distintos (reais), com um número de assentos realista; assuma que as primeiras ~10% filas são de 1a classe\n",
    "- ≥5 voos por dia entre 1 de Janeiro e 31 de Julho de 2025, cobrindo todos os aeroportos e todos os aviões; garanta que para cada voo entre dois aeroportos se segue um voo no sentido oposto; garanta ainda que cada avião tem partida no aeroporto da sua chegada anterior\n",
    "- ≥30.000 bilhetes vendidos até à data presente, correspondendo a ≥10.000 vendas, com todo os bilhetes de voos já realizados tendo feito check-in, e com todos os voos tendo bilhetes de primeira e segunda classe vendidos\n",
    "Deve ainda garantir que todas as consultas necessárias para a realização dos pontos seguintes do projeto produzem um resultado não vazio.\n",
    "\n",
    "O código para preenchimento da base de dados deve ser compilado num ficheiro \"populate.sql\", anexado ao relatório, que contém com comandos INSERT ou alternativamente comandos COPY que populam as tabelas a partir de ficheiros de texto, também eles anexados ao relatório."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "37637f46-470f-431a-9833-4d8665176450",
   "metadata": {
    "tags": []
   },
   "source": [
    "## 3. Desenvolvimento de Aplicação [5 valores]\n",
    "\n",
    "Crie um protótipo de RESTful web service para gestão de consultas por acesso programático à base de dados ‘Aviacao’ através de uma API que devolve respostas em JSON, implementando os seguintes endpoints REST:\n",
    "\n",
    "|Endpoint|Descrição|\n",
    "|--------|---------|\n",
    "|/|Lista todos os aeroportos (nome e cidade).|\n",
    "|/voos/\\<partida>/|Lista todos os voos (número de série do avião,  hora de partida e aeroporto de chegada) que partem do aeroporto de \\<partida> até 12h após o momento da consulta.|\n",
    "|/voos/\\<partida>/\\<chegada>/|Lista os próximos três voos (número de série do avião e hora de partida) entre o aeroporto de \\<partida> e o aeroporto de \\<chegada> para os quais ainda há bilhetes disponíveis.|\n",
    "|/compra/\\<voo>/|Faz uma compra de um ou mais bilhetes para o \\<voo>, populando as tabelas \\<venda> e \\<bilhete>. Recebe como argumentos o nif do cliente, e uma lista de pares (nome de passageiro, classe de bilhete) especificando os bilhetes a comprar.|\n",
    "|/checkin/\\<bilhete>/|Faz o check-in de um bilhete, atribuindo-lhe automaticamente um assento da classe correspondente.|"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "97f45cec-fe42-418a-b85d-c9e51807a42c",
   "metadata": {},
   "source": [
    "## 3. Vistas [2 valores]\n",
    "\n",
    "Crie uma vista materializada que detalhe as informações mais importantes sobre os voos, combinando a informação de várias tabelas da base de dados. A vista deve ter o seguinte esquema:\n",
    "\n",
    " *estatisticas_voos(no_serie, hora_partida, cidade_partida, pais_partida, cidade_chegada, pais_chegada, ano, mes, dia_do_mes, dia_da_semana, passageiros_1c, passageiros_2c, assentos_1c, assentos_2c, vendas_1c, vendas_2c)*\n",
    "\n",
    "em que:\n",
    "- *no_serie, hora_partida*: correspondem aos atributos homónimos da tabela *voo*\n",
    "- *cidade_partida, pais_partida, cidade_chegada, pais_chegada*: correspondem aos atributos *cidade* e *pais* da tabela *aeroporto*, para o aeroporto de *partida* e *chegada* do *voo*\n",
    "- *ano, mes, dia_do_mes* e *dia_da_semana*: são derivados do atributo *hora_partida* da tabela *voo*\n",
    "- *passageiros_1c, passageiros_2c:*: correspondem ao número total de bilhetes vendidos para o voo, de primeira e segunda classe respectivamente\n",
    "- *assentos_1c, assentos_2c:*: correspondem ao número de assentos de primeira e segunda classe no avião que realiza o voo\n",
    "- *vendas_1c, vendas_2c*: correspondem ao somatório total dos preços dos bilhetes vendidos para o voo, de primeira e segunda classe respectivamente"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0bbb2226-5de4-4051-b4c0-9130bd4904f5",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%%sql\n",
    "\n",
    "DROP MATERIALIZED VIEW IF EXISTS estatisticas_voos CASCADE;\n",
    "\n",
    "CREATE MATERIALIZED VIEW estatisticas_voos AS\n",
    "WITH\n",
    "\n",
    "capacidade AS (\n",
    "  SELECT no_serie,\n",
    "         COUNT(*) FILTER (WHERE prim_classe) AS assentos_1c,\n",
    "         COUNT(*) FILTER (WHERE NOT prim_classe) AS assentos_2c\n",
    "    FROM assento\n",
    "   GROUP BY no_serie\n",
    "),\n",
    "\n",
    "vendas AS (\n",
    "  SELECT voo_id,\n",
    "         COUNT(*) FILTER (WHERE prim_classe) AS passageiros_1c,\n",
    "         COUNT(*) FILTER (WHERE NOT prim_classe) AS passageiros_2c,\n",
    "         SUM(preco) FILTER (WHERE prim_classe) AS vendas_1c,\n",
    "         SUM(preco) FILTER (WHERE NOT prim_classe) AS vendas_2c\n",
    "    FROM bilhete\n",
    "   GROUP BY voo_id\n",
    ")\n",
    "SELECT\n",
    "  v.no_serie,\n",
    "  v.hora_partida,\n",
    "  a1.cidade AS cidade_partida,\n",
    "  a1.pais   AS pais_partida,\n",
    "  a2.cidade AS cidade_chegada,\n",
    "  a2.pais   AS pais_chegada,\n",
    "  EXTRACT(YEAR FROM v.hora_partida)::int       AS ano,\n",
    "  EXTRACT(MONTH FROM v.hora_partida)::int      AS mes,\n",
    "  EXTRACT(DAY FROM v.hora_partida)::int        AS dia_do_mes,\n",
    "  EXTRACT(DOW FROM v.hora_partida)::int        AS dia_da_semana,\n",
    "  COALESCE(s.passageiros_1c, 0) AS passageiros_1c,\n",
    "  COALESCE(s.passageiros_2c, 0) AS passageiros_2c,\n",
    "  c.assentos_1c,\n",
    "  c.assentos_2c,\n",
    "  COALESCE(s.vendas_1c, 0)      AS vendas_1c,\n",
    "  COALESCE(s.vendas_2c, 0)      AS vendas_2c\n",
    "FROM voo v\n",
    "JOIN aeroporto a1 ON v.partida = a1.codigo\n",
    "JOIN aeroporto a2 ON v.chegada = a2.codigo\n",
    "JOIN capacidade c ON c.no_serie = v.no_serie\n",
    "LEFT JOIN vendas s ON s.voo_id = v.id;"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "5dff0f43-90cc-4ab5-b874-c3fb24776728",
   "metadata": {},
   "source": [
    "## 5. Análise de Dados SQL e OLAP [5 valores]\n",
    "\n",
    "Usando apenas a vista *estatisticas_voos* desenvolvida no ponto anterior, e **sem recurso ao operador LIMIT e com recurso ao operador WITH apenas se estritamente necessário**, apresente a consulta SQL mais sucinta para cada um dos seguintes objetivos analíticos da empresa. Pode usar agregações OLAP para os objetivos em que lhe parecer adequado."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "bd8d173c-e72f-4e89-8949-e2df3b7b07a3",
   "metadata": {},
   "source": [
    "1. Determinar a(s) rota(s) que tem/têm a maior procura para efeitos de aumentar a frequência de voos dessa(s) rota(s). Entende-se por rota um trajeto aéreo entre quaisquer duas cidades,  independentemente do sentido (e.g., voos Lisboa-Paris e Paris-Lisboa contam para a mesma rota). Considera-se como indicador da procura de uma rota o preenchimento médio dos aviões (i.e., o rácio entre o número total de passageiros e a capacidade total do avião) no último ano."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "bf12ce01-15c0-4e7c-b329-576dd344ebf6",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%%sql\n",
    "-- SELECT ..."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a6f88296-429c-4c1c-9a7a-5cbe9cb65920",
   "metadata": {},
   "source": [
    "2. Determinar as rotas pelas quais nos últimos 3 meses passaram todos os aviões da empresa, para efeitos de melhorar a gestão da frota."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "7aac0901-02ad-4a40-964e-dc03430f8e77",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%%sql\n",
    "-- SELECT ..."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "26cc0735-b0b5-4aad-aeb7-7ce9e35e7fe7",
   "metadata": {},
   "source": [
    "3. Explorar a rentabilidade da empresa (vendas globais e por classe) nas dimensões espaço (global > pais > cidade, para a partida e chegada em simultâneo) e tempo (global > ano > mes > dia_do_mes), como apoio a um relatório executivo."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e0375355-050c-4a7b-8e2c-72fbcf689ac0",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%%sql\n",
    "-- SELECT ..."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "f71f79a7-425e-42a9-a9d3-fb59ebabf4d1",
   "metadata": {},
   "source": [
    "4. Descobrir se há algum padrão ao longo da semana no rácio entre passageiros de primeira e segunda classe, com drill down na dimensão espaço (global > pais > cidade), que justifique uma abordagem mais flexível à divisão das classes."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "9d38176f-b6b0-4e9f-b65b-99cbd2db9d97",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%%sql\n",
    "-- SELECT ..."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "5a75300b-51d0-4512-8b50-ffac98d66070",
   "metadata": {
    "tags": []
   },
   "source": [
    "## 6. Índices [3 valores]\n",
    "\n",
    "É expectável que seja necessário executar consultas semelhantes ao colectivo das consultas do ponto anterior diversas vezes ao longo do tempo, e pretendemos otimizar o desempenho da vista estatisticas_voos para esse efeito. Crie sobre a vista o(s) índice(s) que achar mais indicados para fazer essa otimização, justificando a sua escolha com argumentos teóricos e com demonstração prática do ganho em eficiência do índice por meio do comando EXPLAIN ANALYSE. Deve procurar uma otimização coletiva das consultas, evitando criar índices excessivos, particularmente se estes trazem apenas ganhos incrementais a uma das consultas."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "35f160cc-30e9-4381-9b3e-0d78ef421af8",
   "metadata": {
    "tags": []
   },
   "source": [
    "Código para criação dos índices"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e0f8ef0e-9280-447d-9688-3764228627aa",
   "metadata": {
    "tags": []
   },
   "outputs": [],
   "source": [
    "%%sql\n",
    "-- CREATE INDEX ..."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "69ab3d83",
   "metadata": {
    "tags": []
   },
   "source": [
    "Justificação teórica e prática (sumarizando observações com EXPLAIN ANALYSE)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "b12768c7-efcc-4550-a7c1-7f8bbafd6409",
   "metadata": {},
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
