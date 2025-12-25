#!/usr/bin/python3
import os
from logging.config import dictConfig
from datetime import datetime, timezone

from flask import Flask, jsonify, request
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

# ---------- logging ----------
dictConfig(
    {
        "version": 1,
        "formatters": {
            "default": {
                "format": "[%(asctime)s] %(levelname)s %(module)s:%(lineno)s - %(message)s",
            }
        },
        "handlers": {
            "wsgi": {
                "class": "logging.StreamHandler",
                "stream": "ext://flask.logging.wsgi_errors_stream",
                "formatter": "default",
            }
        },
        "root": {"level": "INFO", "handlers": ["wsgi"]},
    }
)

app = Flask(__name__)
log = app.logger

# ------------------------------------------------------------------
# Database pool
# ------------------------------------------------------------------
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://aviacao:aviacao@localhost:5432/aviacao")


pool = ConnectionPool(
    conninfo=DATABASE_URL,
    kwargs={"autocommit": True, "row_factory": dict_row},
    min_size=1,
    max_size=2,
    open=True,          # open first connection immediately
    timeout=5.0,
)

utcnow = lambda: datetime.now(timezone.utc)
UTCNOW = utcnow


# ------------------------------------------------------------------
# 1) List airports
# ------------------------------------------------------------------
@app.get("/")
def list_aeroportos():
    with pool.connection() as conn, conn.cursor() as cur:
        cur.execute(
            "SELECT nome, cidade FROM aeroporto ORDER BY cidade, nome;"
        )
        return jsonify(cur.fetchall()), 200


# ------------------------------------------------------------------
# 2) Flights from <partida> next 12 h
# ------------------------------------------------------------------
@app.get("/voos/<partida>/")
def voos_partida(partida):
    with pool.connection() as conn, conn.cursor() as cur:
        cur.execute(
            """
            SELECT id, no_serie, hora_partida, chegada
              FROM voo
             WHERE partida = %(partida)s
               AND hora_partida BETWEEN %(now)s
                                   AND %(now)s + interval '12 hours'
             ORDER BY hora_partida;
            """,
            {"partida": partida.upper(), "now": utcnow()},
        )
        return jsonify(cur.fetchall()), 200


# ------------------------------------------------------------------
# 3) Next 3 flights with seats
# ------------------------------------------------------------------
@app.get("/voos/<partida>/<chegada>/")
def voos_livre(partida, chegada):
    with pool.connection() as conn, conn.cursor() as cur:
        cur.execute(
            """
            WITH cap AS (
                SELECT v.id,
                       (SELECT COUNT(*) FROM assento a
                         WHERE a.no_serie = v.no_serie
                           AND a.prim_classe = FALSE) AS total_ec,
                       (SELECT COUNT(*) FROM assento a
                         WHERE a.no_serie = v.no_serie
                           AND a.prim_classe = TRUE)  AS total_fc
                  FROM voo v
                 WHERE v.partida = %(p)s
                   AND v.chegada = %(c)s
                   AND v.hora_partida > %(now)s
            ),
            sold AS (
                SELECT voo_id,
                       COUNT(*) FILTER (WHERE prim_classe) AS sold_fc,
                       COUNT(*) FILTER (WHERE NOT prim_classe) AS sold_ec
                  FROM bilhete
                 GROUP BY voo_id
            )
            SELECT v.id, v.no_serie, v.hora_partida
              FROM voo v
              JOIN cap  ON cap.id = v.id
              LEFT JOIN sold s ON s.voo_id = v.id
             WHERE v.partida = %(p)s AND v.chegada = %(c)s
               AND COALESCE(s.sold_fc, 0) < cap.total_fc
               AND COALESCE(s.sold_ec, 0) < cap.total_ec
             ORDER BY v.hora_partida
             LIMIT 3;
            """,
            {"p": partida.upper(), "c": chegada.upper(), "now": UTCNOW()},
        )
        return jsonify(cur.fetchall()), 200



# ------------------------------------------------------------------
# 4) Compra bilhetes
# ------------------------------------------------------------------
@app.post("/compra/<int:voo_id>/")
def compra(voo_id: int):
    data = request.get_json(force=True, silent=True) or {}
    nif  = data.get("nif_cliente")
    pax  = data.get("passageiros", [])

    if not nif or not pax:
        return jsonify({"msg": "nif_cliente & passageiros mandatory"}), 400

    with pool.connection() as conn, conn.transaction():
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO venda(nif_cliente, balcao, hora) "
                "VALUES (%(nif)s, (SELECT partida FROM voo WHERE id=%(voo)s), %(now)s) "
                "RETURNING codigo_reserva;",
                {"nif": nif, "voo": voo_id, "now": utcnow()},
            )
            reserva = cur.fetchone()["codigo_reserva"]

            bilhetes = []
            for pas in pax:
                nome = pas["nome"]
                fc   = pas["primeira_classe"]

                cur.execute(
                    """
                    SELECT lugar
                      FROM assento a
                     WHERE a.no_serie = (SELECT no_serie FROM voo WHERE id=%(voo)s)
                       AND a.prim_classe = %(fc)s
                       AND NOT EXISTS (
                           SELECT 1 FROM bilhete b
                            WHERE b.voo_id = %(voo)s AND b.lugar = a.lugar
                       )
                     LIMIT 1;
                    """,
                    {"voo": voo_id, "fc": fc},
                )
                seat = cur.fetchone()
                if seat is None:
                    return jsonify({"msg": "no seats left"}), 409

                cur.execute(
                    """
                    INSERT INTO bilhete(
                        voo_id, codigo_reserva, nome_passegeiro,
                        preco, prim_classe, lugar, no_serie)
                    VALUES (
                        %(voo)s, %(res)s, %(nome)s,
                        %(preco)s, %(fc)s, %(lugar)s,
                        (SELECT no_serie FROM voo WHERE id=%(voo)s))
                    RETURNING id;
                    """,
                    {
                        "voo": voo_id,
                        "res": reserva,
                        "nome": nome,
                        "preco": 350.0 if fc else 150.0,
                        "fc": fc,
                        "lugar": seat["lugar"],
                    },
                )
                bilhetes.append(cur.fetchone()["id"])

    return jsonify({"reserva": reserva, "bilhetes": bilhetes}), 201


# ------------------------------------------------------------------
# 5) Check-in
# ------------------------------------------------------------------
@app.post("/checkin/<int:bilhete_id>/")
def checkin(bilhete_id: int):
    with pool.connection() as conn, conn.transaction():
        with conn.cursor() as cur:
            cur.execute(
                "SELECT voo_id, prim_classe, lugar, no_serie "
                "FROM bilhete WHERE id=%(id)s FOR UPDATE;",
                {"id": bilhete_id},
            )
            b = cur.fetchone()
            if b is None:
                return jsonify({"msg": "ticket not found"}), 404
            if b["lugar"]:
                return jsonify({"bilhete": bilhete_id, "assento": b["lugar"]}), 200

            cur.execute(
                """
                SELECT lugar
                  FROM assento
                 WHERE no_serie = %(plane)s
                   AND prim_classe = %(fc)s
                   AND NOT EXISTS (
                       SELECT 1 FROM bilhete
                        WHERE voo_id = %(voo)s AND lugar = assento.lugar
                   )
                 LIMIT 1;
                """,
                {"plane": b["no_serie"], "fc": b["prim_classe"], "voo": b["voo_id"]},
            )
            seat = cur.fetchone()
            if seat is None:
                return jsonify({"msg": "flight full"}), 409

            cur.execute(
                "UPDATE bilhete SET lugar=%(l)s WHERE id=%(id)s;",
                {"l": seat["lugar"], "id": bilhete_id},
            )

    return jsonify({"bilhete": bilhete_id, "assento": seat["lugar"]}), 200


# ------------------------------------------------------------------
@app.get("/ping")
def ping():
    return jsonify({"msg": "pong"}), 200


if __name__ == "__main__":
    app.run()