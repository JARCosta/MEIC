from flask import Flask, request, jsonify
import psycopg2
from psycopg2 import sql
from datetime import datetime, timedelta

app = Flask(__name__)

# Configuração da base de dados
conn = psycopg2.connect(
    dbname="Aviacao",
    user="postgres",
    password="postgres",
    host="postgres",
    port="5432"
)

# Helper para formatar os resultados
def dictfetchall(cur):
    columns = [col[0] for col in cur.description]
    return [dict(zip(columns, row)) for row in cur.fetchall()]

# -----------------------------
# ENDPOINT: Lista todos os aeroportos
# -----------------------------
@app.route("/", methods=["GET"])
def listar_aeroportos():
    """Devolve uma lista com todos os aeroportos (nome e cidade)."""
    with conn.cursor() as cur:
        cur.execute("SELECT nome, cidade FROM aeroporto")
        return jsonify(dictfetchall(cur))

# -----------------------------
# ENDPOINT: Lista voos com partida num dado aeroporto nas próximas 12h
# -----------------------------
@app.route("/voos/<partida>", methods=["GET"])
def listar_voos_partida(partida):
    """Devolve todos os voos com partida no aeroporto <partida> nas próximas 12 horas."""
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT 1 FROM aeroporto WHERE codigo = %s", (partida,))
            if cur.fetchone() is None:
                return jsonify({
                    "erro": f"O aeroporto com código '{partida}' não existe."
                }), 404

            cur.execute("""
                SELECT v.no_serie, a2.nome AS destino, v.hora_partida
                FROM voo v
                JOIN aeroporto a1 ON v.partida = a1.codigo
                JOIN aeroporto a2 ON v.chegada = a2.codigo
                WHERE a1.codigo = %s 
                  AND v.hora_partida BETWEEN NOW() AND NOW() + INTERVAL '12 hours'
            """, (partida,))
            resultados = dictfetchall(cur)

            if not resultados:
                return jsonify({
                    "erro": f"Não há voos a partir de '{partida}' nas próximas 12 horas."
                }), 404

            return jsonify(resultados)

    except Exception as e:
        conn.rollback()
        return jsonify({
            "erro": "Erro interno do servidor",
            "detalhe": str(e)
        }), 500

# -----------------------------
# ENDPOINT: Lista próximos 3 voos com lugares disponíveis entre <partida> e <chegada>
# -----------------------------
@app.route("/voos/<partida>/<chegada>", methods=["GET"])
def listar_voos_disponiveis(partida, chegada):
    """Devolve os próximos 3 voos com lugares disponíveis entre os aeroportos indicados."""
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT 1 FROM aeroporto WHERE codigo = %s", (partida,))
            if cur.fetchone() is None:
                return jsonify({
                    "erro": f"O aeroporto de partida com código '{partida}' não existe."
                }), 404

            cur.execute("SELECT 1 FROM aeroporto WHERE codigo = %s", (chegada,))
            if cur.fetchone() is None:
                return jsonify({
                    "erro": f"O aeroporto de chegada com código '{chegada}' não existe."
                }), 404

            cur.execute("""
                SELECT v.no_serie, v.hora_partida
                FROM voo v
                JOIN aeroporto a1 ON v.partida = a1.codigo
                JOIN aeroporto a2 ON v.chegada = a2.codigo
                WHERE a1.codigo = %s AND a2.codigo = %s
                  AND v.hora_partida > NOW()
                  AND EXISTS (
                    SELECT 1 FROM bilhete b
                    WHERE b.voo_id = v.id AND b.lugar IS NULL
                  )
                ORDER BY v.hora_partida
                LIMIT 3
            """, (partida, chegada))
            resultados = dictfetchall(cur)

            if not resultados:
                return jsonify({
                    "erro": f"Não há voos com lugares disponíveis de '{partida}' para '{chegada}'."
                }), 404

            return jsonify(resultados)

    except Exception as e:
        conn.rollback()
        return jsonify({
            "erro": "Erro interno do servidor",
            "detalhe": str(e)
        }), 500

# -----------------------------
# ENDPOINT: Compra de bilhetes para um voo
# -----------------------------
@app.route("/compra/<int:voo_id>", methods=["POST"])
def comprar_bilhetes(voo_id):
    """Efetua a compra de bilhetes para um voo, com validação da classe e disponibilidade."""
    data = request.get_json()

    if not data:
        return jsonify({"erro": "JSON inválido ou vazio"}), 400

    nif = data.get("nif")
    bilhetes = data.get("bilhetes")

    if not nif or not isinstance(nif, (str, int)):
        return jsonify({"erro": "NIF inválido ou ausente"}), 400

    if not bilhetes or not isinstance(bilhetes, list):
        return jsonify({"erro": "Lista de bilhetes inválida ou ausente"}), 400

    for b in bilhetes:
        if (not isinstance(b, (list, tuple)) or len(b) != 2 or
                not isinstance(b[0], str) or
                not isinstance(b[1], bool)):
            return jsonify({
                "erro": "Formato inválido. Cada bilhete deve ser [nome_passageiro:str, prim_classe:bool]."
            }), 400

    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute("SELECT partida, no_serie FROM voo WHERE id = %s", (voo_id,))
                voo_info = cur.fetchone()
                if not voo_info:
                    return jsonify({"erro": "Voo não encontrado."}), 404
                
                partida, no_serie = voo_info

                count_primaria = sum(1 for b in bilhetes if b[1])
                count_economica = len(bilhetes) - count_primaria

                if count_primaria > 0:
                    cur.execute("""
                        SELECT COUNT(*) FROM assento
                        WHERE no_serie = %s AND prim_classe = TRUE
                          AND lugar NOT IN (
                              SELECT lugar FROM bilhete WHERE voo_id = %s AND lugar IS NOT NULL
                          )
                    """, (no_serie, voo_id))
                    if cur.fetchone()[0] < count_primaria:
                        return jsonify({"erro": "Lugares insuficientes na primeira classe"}), 400

                if count_economica > 0:
                    cur.execute("""
                        SELECT COUNT(*) FROM assento
                        WHERE no_serie = %s AND prim_classe = FALSE
                          AND lugar NOT IN (
                              SELECT lugar FROM bilhete WHERE voo_id = %s AND lugar IS NOT NULL
                          )
                    """, (no_serie, voo_id))
                    if cur.fetchone()[0] < count_economica:
                        return jsonify({"erro": "Lugares insuficientes na classe económica"}), 400

                cur.execute(
                    "INSERT INTO venda (nif_cliente, balcao, hora) VALUES (%s, %s, NOW()) RETURNING codigo_reserva",
                    (nif, partida),
                )
                codigo_reserva = cur.fetchone()[0]

                for b in bilhetes:
                    nome, classe = b[0], b[1]
                    preco = 150.00 if classe else 75.00
                    cur.execute(
                        """
                        INSERT INTO bilhete (voo_id, codigo_reserva, nome_passegeiro, prim_classe, preco, no_serie)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """,
                        (voo_id, codigo_reserva, nome, classe, preco, no_serie),
                    )

        return jsonify({
            "mensagem": "Compra realizada com sucesso.",
            "codigo_reserva": codigo_reserva
        })

    except Exception as e:
        conn.rollback()
        return jsonify({"erro": str(e)}), 400

# -----------------------------
# ENDPOINT: Check-in automático
# -----------------------------
@app.route("/checkin/<int:bilhete_id>", methods=["PUT"])
def checkin_bilhete(bilhete_id):
    """Realiza check-in automático para um bilhete, atribuindo um assento disponível."""
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT b.voo_id, b.prim_classe, v.no_serie
                    FROM bilhete b JOIN voo v ON b.voo_id = v.id
                    WHERE b.id = %s
                """, (bilhete_id,))
                res = cur.fetchone()
                if not res:
                    return jsonify({"erro": "Bilhete não encontrado"}), 404
                voo_id, prim_classe, no_serie = res

                cur.execute("""
                    SELECT lugar FROM assento
                    WHERE no_serie = %s AND prim_classe = %s
                      AND lugar NOT IN (
                        SELECT lugar FROM bilhete WHERE voo_id = %s AND lugar IS NOT NULL
                      )
                    LIMIT 1
                """, (no_serie, prim_classe, voo_id))
                assento = cur.fetchone()
                if not assento:
                    return jsonify({"erro": "Sem assentos disponíveis"}), 400

                cur.execute("""
                    UPDATE bilhete SET lugar = %s, no_serie = %s WHERE id = %s
                """, (assento[0], no_serie, bilhete_id))

        return jsonify({
            "mensagem": f"Check-in realizado com sucesso. Assento: {assento[0]}"
        })

    except Exception as e:
        conn.rollback()
        return jsonify({"erro": str(e)}), 400

# -----------------------------
# INÍCIO DA APLICAÇÃO
# -----------------------------
if __name__ == "__main__":
    app.run(debug=False)