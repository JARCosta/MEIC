{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "19b43aee-c23f-4ef7-8547-9c309b2dbecb",
   "metadata": {},
   "source": [
    "##### Projeto de Bases de Dados - Parte 2\n",
    "\n",
    "### Grupo 49\n",
    "<dl>\n",
    "    <dt>15 horas (33.3%)</dt>\n",
    "    <dd>ist1109656 Baltazar Reis</dd>\n",
    "    <dt>15 horas (33.3%)</dt>\n",
    "    <dd>ist1109536 João Pedro Patrício</dd>\n",
    "    <dt>15 horas (33.3%)</dt>\n",
    "    <dd>ist1109932 Duarte Seixas</dd>\n",
    "<dl>"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "a6545a02-adea-4c57-b704-cfa1f6253e4b",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2025-06-16T20:45:04.390303Z",
     "iopub.status.busy": "2025-06-16T20:45:04.389816Z",
     "iopub.status.idle": "2025-06-16T20:45:06.950067Z",
     "shell.execute_reply": "2025-06-16T20:45:06.947868Z",
     "shell.execute_reply.started": "2025-06-16T20:45:04.390260Z"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "text/html": [
       "<span style=\"None\">Connecting to &#x27;postgresql+psycopg://postgres:***@postgres/aviacao&#x27;</span>"
      ],
      "text/plain": [
       "Connecting to 'postgresql+psycopg://postgres:***@postgres/aviacao'"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "%load_ext sql\n",
    "%config SqlMagic.displaycon = 0\n",
    "%config SqlMagic.displaylimit = 600\n",
    "%sql postgresql+psycopg://postgres:postgres@postgres/aviacao"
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
   "execution_count": 2,
   "id": "c422052c-0463-46ae-9be1-b6f6ed19d2b9",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2025-06-16T20:45:08.848636Z",
     "iopub.status.busy": "2025-06-16T20:45:08.845958Z",
     "iopub.status.idle": "2025-06-16T20:45:08.961957Z",
     "shell.execute_reply": "2025-06-16T20:45:08.959985Z",
     "shell.execute_reply.started": "2025-06-16T20:45:08.848509Z"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "text/html": [
       "<table>\n",
       "    <thead>\n",
       "        <tr>\n",
       "        </tr>\n",
       "    </thead>\n",
       "    <tbody>\n",
       "    </tbody>\n",
       "</table>"
      ],
      "text/plain": [
       "++\n",
       "||\n",
       "++\n",
       "++"
      ]
     },
     "execution_count": 2,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "%%sql\n",
    "\n",
    "DROP TRIGGER IF EXISTS trg_check_ri1_bilhete_assento ON bilhete CASCADE;\n",
    "DROP FUNCTION IF EXISTS  check_ri1_bilhete_assento () CASCADE;\n",
    "\n",
    "CREATE OR REPLACE FUNCTION check_ri1_bilhete_assento() RETURNS TRIGGER AS $$\n",
    "DECLARE \n",
    "    assento_prim_classe BOOLEAN;\n",
    "    assento_no_serie VARCHAR(80);\n",
    "    voo_aviao_no_serie VARCHAR(80);\n",
    "BEGIN \n",
    "    IF NEW.lugar IS NULL OR NEW.no_serie IS NULL THEN\n",
    "        RETURN NEW;\n",
    "    END IF;\n",
    "\n",
    "    SELECT prim_class, no_serie\n",
    "    INTO assento_prim_classe, assento_no_serie -- Guarda os valores nas variáveis\n",
    "    FROM assento \n",
    "    WHERE lugar = NEW.lugar AND no_serie = NEW.no_serie;\n",
    "\n",
    "    IF NEW.prim_class IS DISTINCT FROM assento_prim_classe THEN \n",
    "        RAISE EXCEPTION 'Erro RI-1: Classe do bilhete (%) não corresponde à classe do assento (%) para o assento % no avião %.', NEW.prim_classe, assento_prim_classe_db, NEW.lugar, NEW.no_serie;\n",
    "    END IF;\n",
    "\n",
    "    SELECT no_serie\n",
    "    INTO voo_aviao_no_serie\n",
    "    FROM voo\n",
    "    WHERE id = NEW.voo_id;\n",
    "\n",
    "    IF assento_no_serie IS DISTINCT FROM voo_aviao_no_serie THEN\n",
    "        RAISE EXCEPTION 'Erro RI-1: O avião do assento (%) não corresponde ao avião do voo (%) para o Voo ID %.', assento_no_serie, voo_aviao_no_serie, NEW.voo_id;\n",
    "    END IF;\n",
    "    \n",
    "    RETURN NEW;\n",
    "END;\n",
    "$$ LANGUAGE plpgsql;\n",
    "\n",
    "\n",
    "CREATE TRIGGER trg_check_ri1_bilhete_assento\n",
    "BEFORE INSERT OR UPDATE OF lugar, no_serie, prim_classe ON bilhete\n",
    "FOR EACH ROW\n",
    "EXECUTE FUNCTION check_ri1_bilhete_assento();"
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
   "execution_count": 3,
   "id": "188ec396-6e55-4fd3-b436-dcafe454f677",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2025-06-16T20:45:12.268569Z",
     "iopub.status.busy": "2025-06-16T20:45:12.268089Z",
     "iopub.status.idle": "2025-06-16T20:45:12.312593Z",
     "shell.execute_reply": "2025-06-16T20:45:12.310813Z",
     "shell.execute_reply.started": "2025-06-16T20:45:12.268535Z"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "text/html": [
       "<table>\n",
       "    <thead>\n",
       "        <tr>\n",
       "        </tr>\n",
       "    </thead>\n",
       "    <tbody>\n",
       "    </tbody>\n",
       "</table>"
      ],
      "text/plain": [
       "++\n",
       "||\n",
       "++\n",
       "++"
      ]
     },
     "execution_count": 3,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "%%sql\n",
    "\n",
    "DROP TRIGGER IF EXISTS trg_check_no_bilhetes_prim_classe ON bilhete CASCADE;\n",
    "DROP FUNCTION IF EXISTS  check_no_bilhetes_prim_classe () CASCADE;\n",
    "\n",
    "CREATE OR REPLACE FUNCTION check_no_bilhetes_prim_classe() RETURNS TRIGGER AS $$\n",
    "DECLARE \n",
    "    total_bilhetes_classe_existente INTEGER;\n",
    "    capacidade_aviao_classe INTEGER;\n",
    "    aviao_do_voo_no_serie VARCHAR(80);\n",
    "\n",
    "BEGIN\n",
    "\n",
    "    SELECT no_serie\n",
    "    INTO aviao_do_voo_no_serie\n",
    "    FROM voo\n",
    "    WHERE id = NEW.voo_id;\n",
    "\n",
    "    SELECT COUNT(*) \n",
    "    INTO total_bilhetes_classe_existente\n",
    "    FROM bilhete\n",
    "    WHERE voo_id = NEW.voo_id AND prim_classe = NEW.prim_classe;\n",
    "\n",
    "    total_bilhetes_classe_existente := total_bilhetes_classe_existente + 1;\n",
    "\n",
    "    SELECT COUNT(*)\n",
    "    INTO capacidade_aviao_classe\n",
    "    FROM assento\n",
    "    WHERE assento.no_serie = aviao_do_voo_no_serie AND assento.prim_classe = NEW.prim_classe;\n",
    "\n",
    "    IF total_bilhetes_classe_existente > capacidade_aviao_classe THEN\n",
    "        RAISE EXCEPTION 'Erro RI-2: O número de bilhetes da classe % para o Voo ID % excede a capacidade do avião (%). Limite: %.',\n",
    "                        NEW.prim_classe, NEW.voo_id, total_bilhetes_classe_existente, capacidade_aviao_classe;\n",
    "    END IF;\n",
    "\n",
    "    RETURN NEW;\n",
    "END;\n",
    "$$ LANGUAGE plpgsql;\n",
    "\n",
    "\n",
    "CREATE TRIGGER trg_check_no_bilhetes_prim_classe\n",
    "BEFORE INSERT OR UPDATE OF voo_id, prim_classe ON bilhete\n",
    "FOR EACH ROW \n",
    "EXECUTE FUNCTION check_no_bilhetes_prim_classe();"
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
   "execution_count": 4,
   "id": "f2993b94-77a8-4b09-b522-f39021c55131",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2025-06-16T20:45:15.205422Z",
     "iopub.status.busy": "2025-06-16T20:45:15.203643Z",
     "iopub.status.idle": "2025-06-16T20:45:15.243454Z",
     "shell.execute_reply": "2025-06-16T20:45:15.241432Z",
     "shell.execute_reply.started": "2025-06-16T20:45:15.205380Z"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "text/html": [
       "<table>\n",
       "    <thead>\n",
       "        <tr>\n",
       "        </tr>\n",
       "    </thead>\n",
       "    <tbody>\n",
       "    </tbody>\n",
       "</table>"
      ],
      "text/plain": [
       "++\n",
       "||\n",
       "++\n",
       "++"
      ]
     },
     "execution_count": 4,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "%%sql\n",
    "\n",
    "DROP TRIGGER IF EXISTS trg_check_hora_venda_on_bilhete ON bilhete CASCADE;\n",
    "DROP FUNCTION IF EXISTS check_hora_venda_on_bilhete() CASCADE;\n",
    "\n",
    "CREATE OR REPLACE FUNCTION check_hora_venda_on_bilhete() RETURNS TRIGGER AS $$\n",
    "DECLARE\n",
    "    hora_da_venda TIMESTAMP;\n",
    "    hora_da_partida TIMESTAMP;\n",
    "BEGIN\n",
    "\n",
    "    SELECT hora INTO hora_da_venda\n",
    "    FROM venda\n",
    "    WHERE codigo_reserva = NEW.codigo_reserva;\n",
    "\n",
    "   \n",
    "    SELECT hora_partida INTO hora_da_partida\n",
    "    FROM voo\n",
    "    WHERE id = NEW.voo_id;\n",
    "\n",
    "    \n",
    "    IF hora_da_venda >= hora_da_partida THEN\n",
    "        RAISE EXCEPTION 'Erro RI-3: A hora da venda (%) deve ser anterior à hora de partida do voo (%).', hora_da_venda, hora_da_partida;\n",
    "    END IF;\n",
    "\n",
    "    RETURN NEW;\n",
    "END;\n",
    "$$ LANGUAGE plpgsql;\n",
    "\n",
    "\n",
    "CREATE TRIGGER trg_check_hora_venda_on_bilhete\n",
    "BEFORE INSERT OR UPDATE ON bilhete\n",
    "FOR EACH ROW\n",
    "EXECUTE FUNCTION check_hora_venda_on_bilhete();"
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
   "execution_count": 5,
   "id": "0bbb2226-5de4-4051-b4c0-9130bd4904f5",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2025-06-16T20:45:18.703349Z",
     "iopub.status.busy": "2025-06-16T20:45:18.702062Z",
     "iopub.status.idle": "2025-06-16T20:45:18.974473Z",
     "shell.execute_reply": "2025-06-16T20:45:18.972385Z",
     "shell.execute_reply.started": "2025-06-16T20:45:18.703234Z"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "text/html": [
       "<span style=\"color: green\">1227 rows affected.</span>"
      ],
      "text/plain": [
       "1227 rows affected."
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "text/html": [
       "<table>\n",
       "    <thead>\n",
       "        <tr>\n",
       "        </tr>\n",
       "    </thead>\n",
       "    <tbody>\n",
       "    </tbody>\n",
       "</table>"
      ],
      "text/plain": [
       "++\n",
       "||\n",
       "++\n",
       "++"
      ]
     },
     "execution_count": 5,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "%%sql\n",
    "\n",
    "DROP MATERIALIZED VIEW IF EXISTS estatisticas_voos;\n",
    "    \n",
    "CREATE MATERIALIZED VIEW estatisticas_voos AS \n",
    "\n",
    "SELECT\n",
    "\n",
    "    v.no_serie,\n",
    "    v.hora_partida,\n",
    "\n",
    "    ap.cidade AS cidade_partida,\n",
    "    ap.pais AS pais_partida,\n",
    "    ac.cidade AS cidade_chegada,\n",
    "    ac.pais AS pais_chegada,\n",
    "\n",
    "    EXTRACT(YEAR FROM v.hora_partida) AS ano,\n",
    "    EXTRACT(MONTH FROM v.hora_partida) AS mes,\n",
    "    EXTRACT(DAY FROM v.hora_partida) AS dia_do_mes,\n",
    "    TO_CHAR(v.hora_partida, 'Day') AS dia_da_semana,\n",
    "\n",
    "    COALESCE(SUM(CASE WHEN b.prim_classe IS TRUE THEN 1 ELSE 0 END), 0) AS passageiros_1c,\n",
    "    COALESCE(SUM(CASE WHEN b.prim_classe IS FALSE THEN 1 ELSE 0 END), 0) AS passageiros_2c,\n",
    "    \n",
    "     COALESCE(a_t.assentos_1c, 0) AS assentos_1c,\n",
    "    COALESCE(a_t.assentos_2c, 0) AS assentos_2c,\n",
    "    \n",
    "    COALESCE(SUM(CASE WHEN b.prim_classe IS TRUE THEN b.preco ELSE 0 END), 0) AS vendas_1c,\n",
    "    COALESCE(SUM(CASE WHEN b.prim_classe IS FALSE THEN b.preco ELSE 0 END), 0) AS vendas_2c\n",
    "\n",
    "   \n",
    "    \n",
    "FROM voo v\n",
    "\n",
    "JOIN aeroporto AS ap ON ap.codigo = v.partida\n",
    "JOIN aeroporto AS ac ON ac.codigo = v.chegada\n",
    "\n",
    "LEFT JOIN bilhete AS b ON b.voo_id = v.id\n",
    "\n",
    "LEFT JOIN (\n",
    "    SELECT \n",
    "        no_serie,\n",
    "        COUNT(*) FILTER (WHERE prim_classe IS TRUE) AS assentos_1c,\n",
    "        COUNT(*) FILTER (WHERE prim_classe IS FALSE) AS assentos_2c\n",
    "    FROM assento\n",
    "    GROUP BY no_serie\n",
    ") AS a_t ON a_t.no_serie = v.no_serie\n",
    "\n",
    "GROUP BY\n",
    "    v.no_serie,\n",
    "    v.hora_partida,\n",
    "    ap.cidade,\n",
    "    ap.pais,\n",
    "    ac.cidade,\n",
    "    ac.pais,\n",
    "    a_t.assentos_1c,\n",
    "    a_t.assentos_2c;\n",
    "    "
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
   "execution_count": 6,
   "id": "bf12ce01-15c0-4e7c-b329-576dd344ebf6",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2025-06-16T20:45:21.591654Z",
     "iopub.status.busy": "2025-06-16T20:45:21.590241Z",
     "iopub.status.idle": "2025-06-16T20:45:21.639167Z",
     "shell.execute_reply": "2025-06-16T20:45:21.636827Z",
     "shell.execute_reply.started": "2025-06-16T20:45:21.591597Z"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "text/html": [
       "<span style=\"color: green\">55 rows affected.</span>"
      ],
      "text/plain": [
       "55 rows affected."
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "text/html": [
       "<table>\n",
       "    <thead>\n",
       "        <tr>\n",
       "            <th>origem</th>\n",
       "            <th>destino</th>\n",
       "            <th>total_passageiros_na_rota</th>\n",
       "            <th>total_voos_na_rota</th>\n",
       "            <th>preenchimento_medio_passageiros_por_voo</th>\n",
       "        </tr>\n",
       "    </thead>\n",
       "    <tbody>\n",
       "        <tr>\n",
       "            <td>Paris</td>\n",
       "            <td>Paris</td>\n",
       "            <td>248</td>\n",
       "            <td>8</td>\n",
       "            <td>31.0000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>Porto</td>\n",
       "            <td>117</td>\n",
       "            <td>4</td>\n",
       "            <td>29.2500000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Porto</td>\n",
       "            <td>Rome</td>\n",
       "            <td>57</td>\n",
       "            <td>2</td>\n",
       "            <td>28.5000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>Munich</td>\n",
       "            <td>783</td>\n",
       "            <td>28</td>\n",
       "            <td>27.9642857142857143</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>Porto</td>\n",
       "            <td>223</td>\n",
       "            <td>8</td>\n",
       "            <td>27.8750000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>Porto</td>\n",
       "            <td>248</td>\n",
       "            <td>9</td>\n",
       "            <td>27.5555555555555556</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>Paris</td>\n",
       "            <td>577</td>\n",
       "            <td>21</td>\n",
       "            <td>27.4761904761904762</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Munich</td>\n",
       "            <td>Paris</td>\n",
       "            <td>1018</td>\n",
       "            <td>38</td>\n",
       "            <td>26.7894736842105263</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>London</td>\n",
       "            <td>London</td>\n",
       "            <td>425</td>\n",
       "            <td>16</td>\n",
       "            <td>26.5625000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>London</td>\n",
       "            <td>1594</td>\n",
       "            <td>61</td>\n",
       "            <td>26.1311475409836066</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>574</td>\n",
       "            <td>22</td>\n",
       "            <td>26.0909090909090909</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>642</td>\n",
       "            <td>25</td>\n",
       "            <td>25.6800000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>Paris</td>\n",
       "            <td>1666</td>\n",
       "            <td>65</td>\n",
       "            <td>25.6307692307692308</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>Rome</td>\n",
       "            <td>51</td>\n",
       "            <td>2</td>\n",
       "            <td>25.5000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>Lisbon</td>\n",
       "            <td>662</td>\n",
       "            <td>26</td>\n",
       "            <td>25.4615384615384615</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>Paris</td>\n",
       "            <td>886</td>\n",
       "            <td>35</td>\n",
       "            <td>25.3142857142857143</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>Rome</td>\n",
       "            <td>582</td>\n",
       "            <td>23</td>\n",
       "            <td>25.3043478260869565</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>Madrid</td>\n",
       "            <td>400</td>\n",
       "            <td>16</td>\n",
       "            <td>25.0000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>Munich</td>\n",
       "            <td>474</td>\n",
       "            <td>19</td>\n",
       "            <td>24.9473684210526316</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>Madrid</td>\n",
       "            <td>474</td>\n",
       "            <td>19</td>\n",
       "            <td>24.9473684210526316</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>London</td>\n",
       "            <td>647</td>\n",
       "            <td>26</td>\n",
       "            <td>24.8846153846153846</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>Rome</td>\n",
       "            <td>594</td>\n",
       "            <td>24</td>\n",
       "            <td>24.7500000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>London</td>\n",
       "            <td>Munich</td>\n",
       "            <td>613</td>\n",
       "            <td>25</td>\n",
       "            <td>24.5200000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Paris</td>\n",
       "            <td>Porto</td>\n",
       "            <td>391</td>\n",
       "            <td>16</td>\n",
       "            <td>24.4375000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>London</td>\n",
       "            <td>Paris</td>\n",
       "            <td>2003</td>\n",
       "            <td>82</td>\n",
       "            <td>24.4268292682926829</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>London</td>\n",
       "            <td>Rome</td>\n",
       "            <td>829</td>\n",
       "            <td>34</td>\n",
       "            <td>24.3823529411764706</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Barcelona</td>\n",
       "            <td>Lisbon</td>\n",
       "            <td>336</td>\n",
       "            <td>14</td>\n",
       "            <td>24.0000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Lisbon</td>\n",
       "            <td>Paris</td>\n",
       "            <td>288</td>\n",
       "            <td>12</td>\n",
       "            <td>24.0000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Lisbon</td>\n",
       "            <td>London</td>\n",
       "            <td>812</td>\n",
       "            <td>34</td>\n",
       "            <td>23.8823529411764706</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>London</td>\n",
       "            <td>787</td>\n",
       "            <td>33</td>\n",
       "            <td>23.8484848484848485</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>Madrid</td>\n",
       "            <td>643</td>\n",
       "            <td>27</td>\n",
       "            <td>23.8148148148148148</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Madrid</td>\n",
       "            <td>Paris</td>\n",
       "            <td>1262</td>\n",
       "            <td>53</td>\n",
       "            <td>23.8113207547169811</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>Munich</td>\n",
       "            <td>95</td>\n",
       "            <td>4</td>\n",
       "            <td>23.7500000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Madrid</td>\n",
       "            <td>Porto</td>\n",
       "            <td>427</td>\n",
       "            <td>18</td>\n",
       "            <td>23.7222222222222222</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Barcelona</td>\n",
       "            <td>Madrid</td>\n",
       "            <td>379</td>\n",
       "            <td>16</td>\n",
       "            <td>23.6875000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Barcelona</td>\n",
       "            <td>Copenhagen</td>\n",
       "            <td>615</td>\n",
       "            <td>26</td>\n",
       "            <td>23.6538461538461538</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Barcelona</td>\n",
       "            <td>Rome</td>\n",
       "            <td>375</td>\n",
       "            <td>16</td>\n",
       "            <td>23.4375000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Barcelona</td>\n",
       "            <td>London</td>\n",
       "            <td>726</td>\n",
       "            <td>31</td>\n",
       "            <td>23.4193548387096774</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>Lisbon</td>\n",
       "            <td>421</td>\n",
       "            <td>18</td>\n",
       "            <td>23.3888888888888889</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Madrid</td>\n",
       "            <td>Munich</td>\n",
       "            <td>396</td>\n",
       "            <td>17</td>\n",
       "            <td>23.2941176470588235</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>Barcelona</td>\n",
       "            <td>302</td>\n",
       "            <td>13</td>\n",
       "            <td>23.2307692307692308</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Lisbon</td>\n",
       "            <td>Munich</td>\n",
       "            <td>302</td>\n",
       "            <td>13</td>\n",
       "            <td>23.2307692307692308</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Munich</td>\n",
       "            <td>Rome</td>\n",
       "            <td>46</td>\n",
       "            <td>2</td>\n",
       "            <td>23.0000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>London</td>\n",
       "            <td>Madrid</td>\n",
       "            <td>1065</td>\n",
       "            <td>47</td>\n",
       "            <td>22.6595744680851064</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>London</td>\n",
       "            <td>Porto</td>\n",
       "            <td>452</td>\n",
       "            <td>20</td>\n",
       "            <td>22.6000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Barcelona</td>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>587</td>\n",
       "            <td>26</td>\n",
       "            <td>22.5769230769230769</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Lisbon</td>\n",
       "            <td>Madrid</td>\n",
       "            <td>428</td>\n",
       "            <td>19</td>\n",
       "            <td>22.5263157894736842</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Paris</td>\n",
       "            <td>Rome</td>\n",
       "            <td>472</td>\n",
       "            <td>21</td>\n",
       "            <td>22.4761904761904762</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>Frankfurt</td>\n",
       "            <td>353</td>\n",
       "            <td>16</td>\n",
       "            <td>22.0625000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Barcelona</td>\n",
       "            <td>Paris</td>\n",
       "            <td>616</td>\n",
       "            <td>28</td>\n",
       "            <td>22.0000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Amsterdam</td>\n",
       "            <td>Lisbon</td>\n",
       "            <td>88</td>\n",
       "            <td>4</td>\n",
       "            <td>22.0000000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Barcelona</td>\n",
       "            <td>Munich</td>\n",
       "            <td>328</td>\n",
       "            <td>15</td>\n",
       "            <td>21.8666666666666667</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Madrid</td>\n",
       "            <td>Rome</td>\n",
       "            <td>412</td>\n",
       "            <td>19</td>\n",
       "            <td>21.6842105263157895</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Barcelona</td>\n",
       "            <td>Porto</td>\n",
       "            <td>170</td>\n",
       "            <td>8</td>\n",
       "            <td>21.2500000000000000</td>\n",
       "        </tr>\n",
       "        <tr>\n",
       "            <td>Lisbon</td>\n",
       "            <td>Porto</td>\n",
       "            <td>54</td>\n",
       "            <td>3</td>\n",
       "            <td>18.0000000000000000</td>\n",
       "        </tr>\n",
       "    </tbody>\n",
       "</table>"
      ],
      "text/plain": [
       "+------------+------------+---------------------------+--------------------+-----------------------------------------+\n",
       "|   origem   |  destino   | total_passageiros_na_rota | total_voos_na_rota | preenchimento_medio_passageiros_por_voo |\n",
       "+------------+------------+---------------------------+--------------------+-----------------------------------------+\n",
       "|   Paris    |   Paris    |            248            |         8          |           31.0000000000000000           |\n",
       "| Amsterdam  |   Porto    |            117            |         4          |           29.2500000000000000           |\n",
       "|   Porto    |    Rome    |             57            |         2          |           28.5000000000000000           |\n",
       "| Copenhagen |   Munich   |            783            |         28         |           27.9642857142857143           |\n",
       "| Frankfurt  |   Porto    |            223            |         8          |           27.8750000000000000           |\n",
       "| Copenhagen |   Porto    |            248            |         9          |           27.5555555555555556           |\n",
       "| Frankfurt  |   Paris    |            577            |         21         |           27.4761904761904762           |\n",
       "|   Munich   |   Paris    |            1018           |         38         |           26.7894736842105263           |\n",
       "|   London   |   London   |            425            |         16         |           26.5625000000000000           |\n",
       "| Copenhagen |   London   |            1594           |         61         |           26.1311475409836066           |\n",
       "| Copenhagen | Frankfurt  |            574            |         22         |           26.0909090909090909           |\n",
       "| Amsterdam  | Copenhagen |            642            |         25         |           25.6800000000000000           |\n",
       "| Copenhagen |   Paris    |            1666           |         65         |           25.6307692307692308           |\n",
       "| Amsterdam  |    Rome    |             51            |         2          |           25.5000000000000000           |\n",
       "| Copenhagen |   Lisbon   |            662            |         26         |           25.4615384615384615           |\n",
       "| Amsterdam  |   Paris    |            886            |         35         |           25.3142857142857143           |\n",
       "| Copenhagen |    Rome    |            582            |         23         |           25.3043478260869565           |\n",
       "| Amsterdam  |   Madrid   |            400            |         16         |           25.0000000000000000           |\n",
       "| Frankfurt  |   Munich   |            474            |         19         |           24.9473684210526316           |\n",
       "| Copenhagen |   Madrid   |            474            |         19         |           24.9473684210526316           |\n",
       "| Amsterdam  |   London   |            647            |         26         |           24.8846153846153846           |\n",
       "| Frankfurt  |    Rome    |            594            |         24         |           24.7500000000000000           |\n",
       "|   London   |   Munich   |            613            |         25         |           24.5200000000000000           |\n",
       "|   Paris    |   Porto    |            391            |         16         |           24.4375000000000000           |\n",
       "|   London   |   Paris    |            2003           |         82         |           24.4268292682926829           |\n",
       "|   London   |    Rome    |            829            |         34         |           24.3823529411764706           |\n",
       "| Barcelona  |   Lisbon   |            336            |         14         |           24.0000000000000000           |\n",
       "|   Lisbon   |   Paris    |            288            |         12         |           24.0000000000000000           |\n",
       "|   Lisbon   |   London   |            812            |         34         |           23.8823529411764706           |\n",
       "| Frankfurt  |   London   |            787            |         33         |           23.8484848484848485           |\n",
       "| Frankfurt  |   Madrid   |            643            |         27         |           23.8148148148148148           |\n",
       "|   Madrid   |   Paris    |            1262           |         53         |           23.8113207547169811           |\n",
       "| Amsterdam  |   Munich   |             95            |         4          |           23.7500000000000000           |\n",
       "|   Madrid   |   Porto    |            427            |         18         |           23.7222222222222222           |\n",
       "| Barcelona  |   Madrid   |            379            |         16         |           23.6875000000000000           |\n",
       "| Barcelona  | Copenhagen |            615            |         26         |           23.6538461538461538           |\n",
       "| Barcelona  |    Rome    |            375            |         16         |           23.4375000000000000           |\n",
       "| Barcelona  |   London   |            726            |         31         |           23.4193548387096774           |\n",
       "| Frankfurt  |   Lisbon   |            421            |         18         |           23.3888888888888889           |\n",
       "|   Madrid   |   Munich   |            396            |         17         |           23.2941176470588235           |\n",
       "| Amsterdam  | Barcelona  |            302            |         13         |           23.2307692307692308           |\n",
       "|   Lisbon   |   Munich   |            302            |         13         |           23.2307692307692308           |\n",
       "|   Munich   |    Rome    |             46            |         2          |           23.0000000000000000           |\n",
       "|   London   |   Madrid   |            1065           |         47         |           22.6595744680851064           |\n",
       "|   London   |   Porto    |            452            |         20         |           22.6000000000000000           |\n",
       "| Barcelona  | Frankfurt  |            587            |         26         |           22.5769230769230769           |\n",
       "|   Lisbon   |   Madrid   |            428            |         19         |           22.5263157894736842           |\n",
       "|   Paris    |    Rome    |            472            |         21         |           22.4761904761904762           |\n",
       "| Amsterdam  | Frankfurt  |            353            |         16         |           22.0625000000000000           |\n",
       "| Barcelona  |   Paris    |            616            |         28         |           22.0000000000000000           |\n",
       "| Amsterdam  |   Lisbon   |             88            |         4          |           22.0000000000000000           |\n",
       "| Barcelona  |   Munich   |            328            |         15         |           21.8666666666666667           |\n",
       "|   Madrid   |    Rome    |            412            |         19         |           21.6842105263157895           |\n",
       "| Barcelona  |   Porto    |            170            |         8          |           21.2500000000000000           |\n",
       "|   Lisbon   |   Porto    |             54            |         3          |           18.0000000000000000           |\n",
       "+------------+------------+---------------------------+--------------------+-----------------------------------------+"
      ]
     },
     "execution_count": 6,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "%%sql\n",
    "    \n",
    "SELECT\n",
    "    LEAST(ev.cidade_partida, ev.cidade_chegada) AS origem,\n",
    "    GREATEST(ev.cidade_partida, ev.cidade_chegada) AS destino,\n",
    "\n",
    "    SUM(ev.passageiros_1c + ev.passageiros_2c) AS total_passageiros_na_rota,\n",
    "    COUNT(*) AS total_voos_na_rota,\n",
    "\n",
    "    CAST(SUM(ev.passageiros_1c + ev.passageiros_2c) AS NUMERIC) / COUNT(*) AS preenchimento_medio_passageiros_por_voo\n",
    "\n",
    "FROM estatisticas_voos ev\n",
    "\n",
    "WHERE ev.ano = EXTRACT(YEAR FROM CURRENT_DATE)\n",
    "\n",
    "GROUP BY origem, destino\n",
    "\n",
    "ORDER BY preenchimento_medio_passageiros_por_voo DESC;\n",
    "\n",
    "    "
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
   "execution_count": 7,
   "id": "7aac0901-02ad-4a40-964e-dc03430f8e77",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2025-06-16T20:45:26.181445Z",
     "iopub.status.busy": "2025-06-16T20:45:26.179792Z",
     "iopub.status.idle": "2025-06-16T20:45:26.223550Z",
     "shell.execute_reply": "2025-06-16T20:45:26.221839Z",
     "shell.execute_reply.started": "2025-06-16T20:45:26.181400Z"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "text/html": [
       "<table>\n",
       "    <thead>\n",
       "        <tr>\n",
       "            <th>rota</th>\n",
       "            <th>rota_complemento</th>\n",
       "        </tr>\n",
       "    </thead>\n",
       "    <tbody>\n",
       "    </tbody>\n",
       "</table>"
      ],
      "text/plain": [
       "+------+------------------+\n",
       "| rota | rota_complemento |\n",
       "+------+------------------+\n",
       "+------+------------------+"
      ]
     },
     "execution_count": 7,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "\n",
    "%%sql\n",
    "\n",
    "SELECT\n",
    "    GREATEST(ev.cidade_partida, ev.cidade_chegada) AS rota,\n",
    "    LEAST(ev.cidade_partida, ev.cidade_chegada) AS rota_complemento\n",
    "\n",
    "FROM estatisticas_voos ev\n",
    "\n",
    "WHERE \n",
    "    ev.mes > EXTRACT(MONTH FROM CURRENT_DATE) - 3 OR \n",
    "    ev.mes = EXTRACT(MONTH FROM CURRENT_DATE) - 3 AND ev.dia_do_mes >= EXTRACT(DAY FROM CURRENT_DATE) \n",
    "\n",
    "GROUP BY \n",
    "    rota, rota_complemento\n",
    "HAVING \n",
    "    COUNT (DISTINCT ev.no_serie) = (SELECT COUNT(DISTINCT no_serie) \n",
    "                                    FROM estatisticas_voos \n",
    "                                    WHERE\n",
    "                                            mes > EXTRACT(MONTH FROM CURRENT_DATE) - 3 OR \n",
    "                                            mes = EXTRACT(MONTH FROM CURRENT_DATE) - 3 AND dia_do_mes >= EXTRACT(DAY FROM CURRENT_DATE) );"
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
   "execution_count": 8,
   "id": "9d38176f-b6b0-4e9f-b65b-99cbd2db9d97",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2025-06-16T20:45:41.541568Z",
     "iopub.status.busy": "2025-06-16T20:45:41.541100Z",
     "iopub.status.idle": "2025-06-16T20:45:41.551126Z",
     "shell.execute_reply": "2025-06-16T20:45:41.547718Z",
     "shell.execute_reply.started": "2025-06-16T20:45:41.541528Z"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "UsageError: %%sql is a cell magic, but the cell body is empty. Did you mean the line magic %sql (single %)?\n"
     ]
    }
   ],
   "source": [
    "%%sql\n"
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
   "id": "10c1912c",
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
