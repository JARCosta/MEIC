#!/usr/bin/python3
import os
from logging.config import dictConfig
import json

from flask import Flask, jsonify, make_response, request
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from psycopg.rows import namedtuple_row
from psycopg_pool import ConnectionPool
import random

dictConfig(
    {
        "version": 1,
        "formatters": {
            "default": {
                "format": "[%(asctime)s] %(levelname)s in %(module)s:%(lineno)s - %(funcName)20s(): %(message)s",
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

RATELIMIT_STORAGE_URI = os.environ.get("RATELIMIT_STORAGE_URI", "memory://")

app = Flask(__name__)
app.config.from_prefixed_env()
log = app.logger
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour"],
    storage_uri=RATELIMIT_STORAGE_URI,
)

# Use the DATABASE_URL environment variable if it exists, otherwise use the default.
# Use the format postgres://username:password@hostname/database_name to connect to the database.
DATABASE_URL = os.environ.get("DATABASE_URL", "postgres://Aviacao:Aviacao@postgres/Aviacao")

pool = ConnectionPool(
    conninfo=DATABASE_URL,
    kwargs={
        "autocommit": True,  # If True don’t start transactions automatically.
        "row_factory": namedtuple_row,
    },
    min_size=4,
    max_size=10,
    open=True,
    # check=ConnectionPool.check_connection,
    name="postgres_pool",
    timeout=5,
)


def is_decimal(s):
    """Returns True if string is a parseable float number."""
    try:
        float(s)
        return True
    except ValueError:
        return False


@app.route("/", methods=("GET",))
@limiter.limit("1 per second")
def get_all_airports():
    """Show all the airports, ordered by name."""

    with pool.connection() as conn:
        with conn.cursor() as cur:
            airports = cur.execute(
                """
                SELECT nome, cidade
                FROM aeroporto
                ORDER BY nome DESC;
                """,
                {},
            ).fetchall()
            log.debug(f"Found {cur.rowcount} rows.")

    return jsonify(airports), 200


@app.route("/voos/<partida>/", methods=("GET",))
@limiter.limit("1 per second")
def get_flights_from_departure_airport(partida):
    """Show all of the flights from the specified airport up to the next 12 hours."""

    with pool.connection() as conn:
        with conn.cursor() as cur:
            flights = cur.execute(
                """
                SELECT no_serie, hora_partida, chegada
                FROM voo
                WHERE partida = %(partida)s AND
                hora_partida <= (NOW() + INTERVAL '12 hours');
                """,
                {"partida": partida},
            ).fetchall()
            log.debug(f"Found {cur.rowcount} rows.")

    # At the end of the `connection()` context, the transaction is committed
    # or rolled back, and the connection returned to the pool.

    return jsonify(flights), 200


@app.route(
    "/voos/<partida>/<chegada>/",
    methods=(
        "GET",
    ),
)
def get_next_three_flights_between_airports(partida, chegada):
    """Show the next three flights between two airports where tickets are still available."""

    with pool.connection() as conn:
        with conn.cursor() as cur:
            flights = cur.execute(
                """
                WITH future_flights as (
                    SELECT id, no_serie, hora_partida
                    FROM voo
                    WHERE partida = %(partida)s AND chegada = %(chegada)s AND hora_partida > NOW()
                ),
                total_seats as (
                    SELECT id AS voo_id, no_serie, hora_partida, COUNT(lugar) as available
                    FROM future_flights JOIN assento USING (no_serie)
                    GROUP BY voo_id, no_serie, hora_partida
                ),
                sold_seats AS (
                    SELECT voo_id, COUNT(lugar) as sold
                    FROM bilhete WHERE voo_id in (SELECT id from future_flights)
                    AND lugar IS NOT NULL
                    GROUP BY voo_id
                )
                SELECT no_serie, hora_partida
                FROM total_seats LEFT JOIN sold_seats USING (voo_id)
                WHERE available > COALESCE(sold, 0)
                ORDER BY hora_partida
                LIMIT 3;
                """,
                {"partida": partida, "chegada": chegada},
            ).fetchall()
            log.debug(f"Updated {cur.rowcount} rows.")


    return jsonify(flights), 200


@app.route(
    "/compra/<voo>/",
    methods=(
        "POST",
    ),
)
def buy_tickets(voo):
    """Buys one or more tickets to the specified flight."""

    args = request.args
    arg_names = ['nif', 'bilhetes']
    error = None
    for arg in arg_names:
        if arg not in args:
            error = f"{arg.capitalize()} is required."

    nif = args.get('nif')
    bilhetes = json.loads(args.get('bilhetes'))
    
    if error is not None:
        return jsonify({"message": error, "status": "error"}), 400

    with pool.connection() as conn:
        with conn.cursor() as cur:
            try:
                with conn.transaction():
                    flight_data = cur.execute(
                        """
                        SELECT no_serie FROM voo WHERE id = %(id)s;        
                        """, {"id": voo}).fetchone()
                    if flight_data is not None:
                        serial = flight_data[0]
                    else:
                        return jsonify({"message": "Flight not found.", "status": "error"}), 404

                    codigo_venda = cur.execute(
                        """
                        INSERT INTO venda (nif_cliente, balcao, hora) VALUES (%(nif)s, NULL, NOW()) RETURNING codigo_reserva;
                        """,
                        {"nif": nif},
                    ).fetchone()
                    if codigo_venda is not None:
                        codigo_venda = codigo_venda[0]
                    else: 
                        error = "Sale not found."
                        return jsonify({"message": "Sale not found.", "status": "error"}), 404
                    added = []
                    for bilhete in bilhetes:
                        nome_passageiro = ""
                        classe = 0
                        if bilhete[0] is not None:
                            nome_passageiro = bilhete[0]
                        else:
                            error = "Passenger name not found."
                        if bilhete[1] is not None:
                            classe = bilhete[1]
                        else:
                            error = "Class not found."
                        if error is not None:
                            return jsonify({"message": error, "status": "error"}), 404
                        preco = (500 if classe == 1 else 250) * random.random()
                        added_bilhete = cur.execute(
                            """INSERT INTO bilhete (voo_id, codigo_reserva, nome_passegeiro, preco, prim_classe, no_serie)
                                VALUES (%(id)s, %(codigo_reserva)s, %(nome_passageiro)s, %(preco)s, %(classe)s, %(no_serie)s) RETURNING *;""",
                                 {"id": voo, "codigo_reserva": codigo_venda, "nome_passageiro": nome_passageiro,
                                 "preco": preco, "classe": (classe == 1), "no_serie": serial}
                        ).fetchone()
                        added.append(added_bilhete)
            except Exception as e:
                return jsonify({"message": str(e), "status": "error"}), 500
    # The connection is returned to the pool at the end of the `connection()` context
    return jsonify(added), 200

@app.route(
    "/checkin/<bilhete>/",
    methods=(
        "PUT",
    ),
)
def check_in(bilhete):
    with pool.connection() as conn:
        with conn.cursor() as cur:
            try:
                with conn.transaction():
                    ticket_data = cur.execute(
                        """
                        SELECT no_serie, voo_id, lugar FROM bilhete WHERE id = %(bilhete)s;
                        """, {"bilhete": bilhete}
                    ).fetchone()
                    serial = ""
                    flight_id = 0
                    if ticket_data is not None:
                        serial = ticket_data[0]
                        flight_id = ticket_data[1]
                        if ticket_data[2] is not None:
                            return jsonify({"message": "Ticket has already been checked in.", "status": "error"}), 500
                        
                    seat = cur.execute(
                        """
                        SELECT lugar from assento WHERE no_serie = %(serial)s AND (lugar, %(voo_id)s) not in (
                            SELECT lugar, voo_id from bilhete
                        ) ORDER BY RANDOM() LIMIT 1;
                        """, {"serial": serial, "voo_id": flight_id}
                    ).fetchone()
                    if seat is not None:
                        seat = seat[0]
                    else:
                        return jsonify({"message": "No seats available for this flight", "status": "error"})
                    print(seat)
                    ticket = cur.execute(
                        """
                        UPDATE bilhete
                        SET lugar = %(seat)s
                        WHERE id = %(bilhete)s
                        RETURNING *;
                        """, {"seat": seat, "bilhete": bilhete}
                    ).fetchone()
            except Exception as e:
                return jsonify({"message": str(e), "status": "error"}), 500
    return jsonify(ticket), 200



@app.route("/ping", methods=("GET",))
@limiter.exempt
def ping():
    log.debug("ping!")
    return jsonify({"message": "pong!", "status": "success"})


if __name__ == "__main__":
    app.run()
