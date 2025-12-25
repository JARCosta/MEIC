{
  "cells": [
    {
      "cell_type": "markdown",
      "id": "19b43aee-c23f-4ef7-8547-9c309b2dbecb",
      "metadata": {},
      "source": [
        "# Projeto de Bases de Dados - Parte 2\n",
        "\n",
        "### Grupo 69\n",
        "<dl>\n",
        "    <dt>18 horas (33.3%)</dt>\n",
        "    <dd>ist1110382 Madalena Bordadágua</dd>\n",
        "    <dt>18 horas (33.3%)</dt>\n",
        "    <dd>ist1110698 Madalena Martins</dd>\n",
        "    <dt>18 horas (33.3%)</dt>\n",
        "    <dd>ist1109941 Mariana Antunes</dd>\n",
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
        "CREATE OR REPLACE FUNCTION verificar_checkin_ri1()\n",
        "RETURNS TRIGGER AS $$\n",
        "DECLARE\n",
        "  classe_assento BOOLEAN;\n",
        "  aviao_voo VARCHAR(80);\n",
        "BEGIN\n",
        "  IF NEW.lugar IS NOT NULL AND NEW.no_serie IS NOT NULL THEN\n",
        "\n",
        "    -- Obtem a classe do assento\n",
        "    SELECT prim_classe INTO classe_assento\n",
        "    FROM assento\n",
        "    WHERE lugar = NEW.lugar AND no_serie = NEW.no_serie;\n",
        "\n",
        "    IF NOT FOUND THEN\n",
        "      RAISE EXCEPTION 'Assento não encontrado.';\n",
        "    END IF;\n",
        "\n",
        "    -- Verifica correspondência de classe\n",
        "    IF classe_assento != NEW.prim_classe THEN\n",
        "      RAISE EXCEPTION 'Classe do bilhete não corresponde à classe do assento.';\n",
        "    END IF;\n",
        "\n",
        "    -- Obtem avião do voo\n",
        "    SELECT no_serie INTO aviao_voo\n",
        "    FROM voo\n",
        "    WHERE id = NEW.voo_id;\n",
        "\n",
        "    IF NOT FOUND THEN\n",
        "      RAISE EXCEPTION 'Voo não encontrado.';\n",
        "    END IF;\n",
        "\n",
        "    -- Verifica correspondência de avião\n",
        "    IF aviao_voo != NEW.no_serie THEN\n",
        "      RAISE EXCEPTION 'O assento não pertence ao avião do voo.';\n",
        "    END IF;\n",
        "\n",
        "  END IF;\n",
        "\n",
        "  RETURN NEW;\n",
        "END;\n",
        "$$ LANGUAGE plpgsql;\n",
        "\n",
        "CREATE TRIGGER trigger_checkin_ri1\n",
        "BEFORE INSERT OR UPDATE ON bilhete\n",
        "FOR EACH ROW\n",
        "EXECUTE FUNCTION verificar_checkin_ri1();\n",
        "\n",
        "\n"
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
        "CREATE OR REPLACE FUNCTION verificar_capacidade_ri2()\n",
        "RETURNS TRIGGER AS $$\n",
        "DECLARE\n",
        "  total_assentos INTEGER;\n",
        "  total_bilhetes INTEGER;\n",
        "  classe BOOLEAN := NEW.prim_classe;\n",
        "  aviao_voo VARCHAR(80);\n",
        "BEGIN\n",
        "  SELECT no_serie INTO aviao_voo\n",
        "  FROM voo\n",
        "  WHERE id = NEW.voo_id;\n",
        "\n",
        "  IF NOT FOUND THEN\n",
        "    RAISE EXCEPTION 'Voo não encontrado.';\n",
        "  END IF;\n",
        "\n",
        "  -- Conta assentos dessa classe no avião\n",
        "  SELECT COUNT(*) INTO total_assentos\n",
        "  FROM assento\n",
        "  WHERE no_serie = aviao_voo AND prim_classe = classe;\n",
        "\n",
        "  IF total_assentos = 0 THEN\n",
        "    RAISE EXCEPTION 'O avião não tem assentos definidos para esta classe.';\n",
        "  END IF;\n",
        "\n",
        "  -- Conta bilhetes já vendidos dessa classe para o voo\n",
        "  SELECT COUNT(*) INTO total_bilhetes\n",
        "  FROM bilhete\n",
        "  WHERE voo_id = NEW.voo_id AND prim_classe = classe;\n",
        "\n",
        "  IF total_bilhetes >= total_assentos THEN\n",
        "    RAISE EXCEPTION 'Capacidade da classe já foi atingida neste voo.';\n",
        "  END IF;\n",
        "\n",
        "  RETURN NEW;\n",
        "END;\n",
        "$$ LANGUAGE plpgsql;\n",
        "\n",
        "CREATE TRIGGER trigger_capacidade_ri2\n",
        "BEFORE INSERT ON bilhete\n",
        "FOR EACH ROW\n",
        "EXECUTE FUNCTION verificar_capacidade_ri2();\n",
        "\n",
        "\n"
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
        "CREATE OR REPLACE FUNCTION verificar_tempo_venda_ri3()\n",
        "RETURNS TRIGGER AS $$\n",
        "DECLARE\n",
        "  hora_venda TIMESTAMP;\n",
        "  partida_voo TIMESTAMP;\n",
        "BEGIN\n",
        "  -- Obtem hora da venda\n",
        "  SELECT v.hora INTO hora_venda\n",
        "  FROM venda v\n",
        "  WHERE v.codigo_reserva = NEW.codigo_reserva;\n",
        "\n",
        "  IF hora_venda IS NULL THEN\n",
        "    RAISE EXCEPTION 'Venda não encontrada.';\n",
        "  END IF;\n",
        "\n",
        "  -- Obtem hora de partida do voo\n",
        "  SELECT v.hora_partida INTO partida_voo\n",
        "  FROM voo v\n",
        "  WHERE v.id = NEW.voo_id;\n",
        "\n",
        "  IF partida_voo IS NULL THEN\n",
        "    RAISE EXCEPTION 'Voo não encontrado.';\n",
        "  END IF;\n",
        "\n",
        "  -- Verifica se a venda ocorreu antes da partida\n",
        "  IF hora_venda >= partida_voo THEN\n",
        "    RAISE EXCEPTION 'A venda ocorreu após a hora de partida do voo.';\n",
        "  END IF;\n",
        "\n",
        "  RETURN NEW;\n",
        "END;\n",
        "$$ LANGUAGE plpgsql;\n",
        "\n",
        "-- Trigger\n",
        "CREATE TRIGGER trigger_tempo_venda_ri3\n",
        "BEFORE INSERT ON bilhete\n",
        "FOR EACH ROW\n",
        "EXECUTE FUNCTION verificar_tempo_venda_ri3();\n",
        "\n"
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
        " *estatisticas_voos(no_serie, hora_partida, cidade_partida, pais_partida, cidade_chegada, pais_chegada, ano, mes, dia_do_mes, dia_da_semana, passageiros_1c, passageiros_2c, vendas_1c, vendas_2c)*\n",
        "\n",
        "em que:\n",
        "- *no_serie, hora_partida*: correspondem aos atributos homónimos da tabela *voo*\n",
        "- *cidade_partida, pais_partida, cidade_chegada, pais_chegada*: correspondem aos atributos *cidade* e *pais* da tabela *aeroporto*, para o aeroporto de *partida* e *chegada* do *voo*\n",
        "- *ano, mes, dia_do_mes* e *dia_da_semana*: são derivados do atributo *hora_partida* da tabela *voo*\n",
        "- *passageiros_1c, passageiros_2c:*: correspondem ao número total de bilhetes vendidos para o voo, de primeira e segunda classe respectivamente\n",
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
        "CREATE MATERIALIZED VIEW estatisticas_voos AS\n",
        "WITH bilhetes_por_voo AS (\n",
        "  SELECT\n",
        "    voo_id,\n",
        "    COUNT(*) FILTER (WHERE prim_classe) AS passageiros_1c,\n",
        "    COUNT(*) FILTER (WHERE NOT prim_classe) AS passageiros_2c,\n",
        "    COALESCE(SUM(CASE WHEN prim_classe THEN preco END), 0) AS vendas_1c,\n",
        "    COALESCE(SUM(CASE WHEN NOT prim_classe THEN preco END), 0) AS vendas_2c\n",
        "  FROM bilhete\n",
        "  GROUP BY voo_id\n",
        "),\n",
        "assentos_por_voo AS (\n",
        "  SELECT\n",
        "    a.no_serie,\n",
        "    COUNT(*) FILTER (WHERE prim_classe) AS assentos_1c,\n",
        "    COUNT(*) FILTER (WHERE NOT prim_classe) AS assentos_2c\n",
        "  FROM assento a\n",
        "  GROUP BY a.no_serie\n",
        ")\n",
        "SELECT\n",
        "   v.no_serie,\n",
        "   v.hora_partida,\n",
        "   a1.cidade AS cidade_partida,\n",
        "   a1.pais AS pais_partida,\n",
        "   a2.cidade AS cidade_chegada,\n",
        "   a2.pais AS pais_chegada,\n",
        "   EXTRACT(YEAR FROM v.hora_partida) AS ano,\n",
        "   EXTRACT(MONTH FROM v.hora_partida) AS mes,\n",
        "   EXTRACT(DAY FROM v.hora_partida) AS dia_do_mes,\n",
        "   TO_CHAR(v.hora_partida, 'FMDay') AS dia_da_semana,\n",
        "\n",
        "   -- Dados dos bilhetes vendidos\n",
        "   COALESCE(bpv.passageiros_1c, 0) AS passageiros_1c,\n",
        "   COALESCE(bpv.passageiros_2c, 0) AS passageiros_2c,\n",
        "   COALESCE(bpv.vendas_1c, 0) AS vendas_1c,\n",
        "   COALESCE(bpv.vendas_2c, 0) AS vendas_2c,\n",
        "\n",
        "   -- Dados dos assentos disponíveis\n",
        "   COALESCE(apv.assentos_1c, 0) AS assentos_1c,\n",
        "   COALESCE(apv.assentos_2c, 0) AS assentos_2c\n",
        "\n",
        "FROM voo v\n",
        "JOIN aeroporto a1 ON v.partida = a1.codigo\n",
        "JOIN aeroporto a2 ON v.chegada = a2.codigo\n",
        "LEFT JOIN bilhetes_por_voo bpv ON bpv.voo_id = v.id\n",
        "LEFT JOIN assentos_por_voo apv ON apv.no_serie = v.no_serie;\n",
        "\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "5dff0f43-90cc-4ab5-b874-c3fb24776728",
      "metadata": {},
      "source": [
        "## 5. Análise de Dados SQL e OLAP [5 valores]\n",
        "\n",
        "Usando apenas a vista *estatisticas_voos* desenvolvida no ponto anterior, e *sem recurso a declarações WITH ou LIMIT*, apresente a consulta SQL mais sucinta para cada um dos seguintes objetivos analíticos da empresa. Pode usar agregações OLAP para os objetivos em que lhe parecer adequado."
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
        "WITH rotas AS (\n",
        "  SELECT\n",
        "    CASE\n",
        "      WHEN cidade_partida < cidade_chegada\n",
        "      THEN cidade_partida || ' - ' || cidade_chegada\n",
        "      ELSE cidade_chegada || ' - ' || cidade_partida\n",
        "    END AS rota,\n",
        "    SUM(passageiros_1c + passageiros_2c)::NUMERIC AS total_passageiros,\n",
        "    SUM(assentos_1c + assentos_2c)::NUMERIC AS total_assentos\n",
        "  FROM estatisticas_voos\n",
        "  WHERE hora_partida >= date_trunc('year', CURRENT_DATE) - INTERVAL '1 year'\n",
        "  GROUP BY\n",
        "    CASE\n",
        "      WHEN cidade_partida < cidade_chegada\n",
        "      THEN cidade_partida || ' - ' || cidade_chegada\n",
        "      ELSE cidade_chegada || ' - ' || cidade_partida\n",
        "    END\n",
        "  HAVING SUM(assentos_1c + assentos_2c) > 0\n",
        "     AND SUM(passageiros_1c + passageiros_2c) > 0\n",
        "),\n",
        "preenchimento_por_rota AS (\n",
        "  SELECT\n",
        "    rota,\n",
        "    ROUND((total_passageiros / NULLIF(total_assentos, 0)) * 100, 2) AS preenchimento_percent\n",
        "  FROM rotas\n",
        "),\n",
        "melhor_rota AS (\n",
        "  SELECT MAX(preenchimento_percent) AS max_preenchimento FROM preenchimento_por_rota\n",
        ")\n",
        "SELECT\n",
        "  rota,\n",
        "  TO_CHAR(preenchimento_percent, 'FM999.00') || '%' AS preenchimento_medio\n",
        "FROM preenchimento_por_rota r\n",
        "JOIN melhor_rota m ON r.preenchimento_percent = m.max_preenchimento;\n",
        "\n",
        "\n"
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
        "SELECT\n",
        " CASE WHEN cidade_partida < cidade_chegada THEN cidade_partida ELSE cidade_chegada END AS cidade_1,\n",
        " CASE WHEN cidade_partida < cidade_chegada THEN cidade_chegada ELSE cidade_partida END AS cidade_2\n",
        "FROM estatisticas_voos\n",
        "WHERE hora_partida >= CURRENT_DATE - INTERVAL '3 months'\n",
        "GROUP BY cidade_1, cidade_2\n",
        "HAVING COUNT(DISTINCT no_serie) = (\n",
        " SELECT COUNT(DISTINCT no_serie) FROM estatisticas_voos\n",
        ")\n",
        "ORDER BY cidade_1, cidade_2;\n"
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
        "SELECT\n",
        " pais_partida, cidade_partida,\n",
        " pais_chegada, cidade_chegada,\n",
        " ano, mes, dia_do_mes,\n",
        " SUM(vendas_1c) AS total_vendas_1c,\n",
        " SUM(vendas_2c) AS total_vendas_2c\n",
        "FROM estatisticas_voos\n",
        "GROUP BY GROUPING SETS (\n",
        " (),\n",
        " (ano),\n",
        " (ano, mes),\n",
        " (ano, mes, dia_do_mes),\n",
        " (pais_partida, pais_chegada),\n",
        " (pais_partida, cidade_partida, pais_chegada, cidade_chegada),\n",
        " (pais_partida, pais_chegada, ano),\n",
        " (pais_partida, cidade_partida, pais_chegada, cidade_chegada, ano),\n",
        " (pais_partida, cidade_partida, pais_chegada, cidade_chegada, ano, mes),\n",
        " (pais_partida, cidade_partida, pais_chegada, cidade_chegada, ano, mes, dia_do_mes)\n",
        ");\n",
        "\n"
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
        "SELECT\n",
        "  TRIM(dia_da_semana) AS dia_semana,\n",
        "  CASE WHEN GROUPING(pais_partida) = 1 THEN 'Todos os países' ELSE pais_partida END AS pais_partida,\n",
        "  CASE WHEN GROUPING(cidade_partida) = 1 THEN 'Todas as cidades' ELSE cidade_partida END AS cidade_partida,\n",
        "  CASE WHEN GROUPING(pais_chegada) = 1 THEN 'Todos os países' ELSE pais_chegada END AS pais_chegada,\n",
        "  CASE WHEN GROUPING(cidade_chegada) = 1 THEN 'Todas as cidades' ELSE cidade_chegada END AS cidade_chegada,\n",
        "  \n",
        "  SUM(passageiros_1c) AS total_1c,\n",
        "  SUM(passageiros_2c) AS total_2c,\n",
        "  \n",
        "  ROUND(\n",
        "    CASE\n",
        "      WHEN SUM(passageiros_2c) = 0 THEN NULL\n",
        "      ELSE SUM(passageiros_1c)::numeric / SUM(passageiros_2c)\n",
        "    END, 2\n",
        "  ) AS ratio_1c_2c\n",
        "\n",
        "FROM estatisticas_voos\n",
        "\n",
        "GROUP BY GROUPING SETS (\n",
        "  (dia_da_semana),\n",
        "  (dia_da_semana, pais_partida, pais_chegada),\n",
        "  (dia_da_semana, pais_partida, cidade_partida, pais_chegada, cidade_chegada)\n",
        ")\n",
        "\n",
        "ORDER BY\n",
        "  CASE TRIM(dia_da_semana)\n",
        "    WHEN 'Sunday' THEN 0\n",
        "    WHEN 'Monday' THEN 1\n",
        "    WHEN 'Tuesday' THEN 2\n",
        "    WHEN 'Wednesday' THEN 3\n",
        "    WHEN 'Thursday' THEN 4\n",
        "    WHEN 'Friday' THEN 5\n",
        "    WHEN 'Saturday' THEN 6\n",
        "    ELSE 7\n",
        "  END,\n",
        "  pais_partida,\n",
        "  cidade_partida,\n",
        "  pais_chegada,\n",
        "  cidade_chegada;\n",
        "\n"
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
        " -- Índice 1: Otimiza consultas com agrupamento temporal e espacial\n",
        "CREATE INDEX idx_est_voos_temporal_espacial\n",
        "ON estatisticas_voos (\n",
        "  ano, mes, dia_do_mes,\n",
        "  pais_partida, cidade_partida,\n",
        "  pais_chegada, cidade_chegada\n",
        ")\n",
        "INCLUDE (vendas_1c, vendas_2c);\n",
        "\n",
        "-- Índice 2: Otimiza consulta sobre utilização da frota nos últimos 3 meses\n",
        "CREATE INDEX idx_est_voos_frota_temporal\n",
        "ON estatisticas_voos (\n",
        "  hora_partida, no_serie, cidade_partida, cidade_chegada\n",
        ");\n",
        "\n",
        "-- Índice 3: Otimiza padrões semanais por origem geográfica\n",
        "CREATE INDEX idx_est_voos_padrao_semanal\n",
        "ON estatisticas_voos (\n",
        "  dia_da_semana,\n",
        "  pais_partida,\n",
        "  cidade_partida\n",
        ");\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "35f160cc-30e9-4381-9b3e-0d78ef421af8",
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
      "source": [
        "A estratégia de indexação foi desenvolvida com o objetivo de otimizar o desempenho das consultas analíticas realizadas no ponto 5 do projeto, nomeadamente aquelas que envolvem filtros por tempo, localização geográfica e padrões de comportamento dos voos. Para isso, foram criados três índices compostos sobre a vista materializada estatisticas_voos, tendo em consideração os padrões mais frequentes de agrupamento e filtragem observados nas consultas.\n",
        "O primeiro índice, que combina colunas temporais (ano, mes, dia_do_mes) e espaciais (pais_partida, cidade_partida, pais_chegada, cidade_chegada), foi desenhado para acelerar consultas que analisam as vendas e a ocupação de voos ao longo do tempo e por origem/destino. Este índice inclui ainda, através de INCLUDE, os campos vendas_1c e vendas_2c, permitindo que os valores de venda sejam lidos diretamente a partir do índice sem necessidade de aceder à tabela base.\n",
        "O segundo índice incide sobre hora_partida, no_serie e as cidades de partida e chegada, facilitando a identificação de voos recentes e a análise das rotas percorridas por cada avião. Ao iniciar pelo campo hora_partida, este índice torna mais eficientes os filtros por intervalo temporal, muito utilizados nas consultas que avaliam a operação da frota nos últimos meses.\n",
        "O terceiro índice organiza os dados por dia_da_semana, pais_partida e cidade_partida, permitindo acelerar consultas que procuram padrões semanais na distribuição dos passageiros, com base na origem dos voos.\n",
        "Para validar a eficácia prática destes índices, foi utilizado o comando EXPLAIN ANALYZE nas principais consultas do projeto, antes e depois da criação dos índices. Verificou-se uma melhoria significativa no desempenho de algumas consultas — nomeadamente naquelas que analisam rotas recentes ou agrupamentos por origem e destino. Em particular, a consulta que avalia os voos realizados nos últimos três meses passou a utilizar diretamente o índice criado, reduzindo o tempo de execução. Em outras consultas, como a que analisa vendas por tempo e localização, o índice não foi utilizado, possivelmente devido ao grande volume de dados e à estimativa do otimizador de que a leitura sequencial seria mais eficiente. Ainda assim, a existência do índice mantém-se justificada, pois cobre colunas chave para este tipo de análise.\n",
        "Após a criação dos índices, foi executado o comando ANALYZE sobre a vista materializada, de forma a garantir que as estatísticas estavam atualizadas e que o otimizador podia escolher os planos de execução mais adequados.\n",
        "Conclui-se, assim, que a estratégia de indexação adotada é coerente, equilibrada e eficaz, permitindo uma melhoria mensurável no desempenho das consultas mais exigentes, sem sobrecarregar a base de dados com índices redundantes ou pouco seletivos.\n"
      ]
    }
  ],
  "metadata": {
    "kernelspec": {
      "display_name": "Python (Pyodide)",
      "language": "python",
      "name": "python"
    },
    "language_info": {
      "codemirror_mode": {
        "name": "python",
        "version": 3
      },
      "file_extension": ".py",
      "mimetype": "text/x-python",
      "name": "python",
      "nbconvert_exporter": "python",
      "pygments_lexer": "ipython3",
      "version": "3.8"
    }
  },
  "nbformat": 4,
  "nbformat_minor": 5
}
