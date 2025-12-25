# -*- coding: utf-8 -*-
from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from typing import List, Dict, Any

from flask import Flask, jsonify, request, abort, make_response
from psycopg_pool import ConnectionPool
from psycopg.rows import namedtuple_row

# ---------------------------------------------------------------------------
# Configuração da BD
# ---------------------------------------------------------------------------
DATABASE_URL = "postgres://aviacao:aviacao@postgres/aviacao" 

pool = ConnectionPool(
    conninfo=DATABASE_URL,
    kwargs={
        "autocommit": True,
        "row_factory": namedtuple_row,
    },
    min_size=4,
    max_size=20,
    open=True,
    timeout=10,
)

def get_conn():
    return pool.connection()

def _as_dicts(rows):
    return [r._asdict() for r in rows]

# ---------------------------------------------------------------------------
# Flask app
# ---------------------------------------------------------------------------
app = Flask(__name__)
_last_refresh: datetime = datetime.min

@app.get("/")
def aeroportos():
    q = "SELECT nome, cidade FROM aeroporto ORDER BY cidade, nome"
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(q)
        rows = cur.fetchall()
    return jsonify(_as_dicts(rows)), 200

@app.get("/voos")
def voos_12h():
    origem = request.args.get("from")
    now = datetime.now(timezone.utc)
    limite = now + timedelta(hours=12)

    q = """
        SELECT id AS voo_id, no_serie, hora_partida, partida, chegada
        FROM voo
        WHERE hora_partida BETWEEN %s AND %s
    """
    params = [now, limite]

    if origem:
        q += " AND partida = %s"
        params.append(origem.upper())

    q += " ORDER BY hora_partida"

    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(q, params)
        rows = cur.fetchall()
    return jsonify(_as_dicts(rows)), 200

@app.get("/voos/<partida>/")
def voos_from(partida: str):
    now = datetime.now(timezone.utc)
    limite = now + timedelta(hours=12)
    q = """
        SELECT id AS voo_id, no_serie, hora_partida, chegada
        FROM voo
        WHERE partida = %s AND hora_partida BETWEEN %s AND %s
        ORDER BY hora_partida
    """
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(q, (partida.upper(), now, limite))
        rows = cur.fetchall()
    return jsonify(_as_dicts(rows)), 200

@app.get("/voos/<partida>/<chegada>/")
def voos_disponiveis(partida: str, chegada: str):
    now = datetime.now(timezone.utc)
    q = """
        SELECT v.id, v.no_serie, v.hora_partida
        FROM voo v
        WHERE v.partida = %s
          AND v.chegada = %s
          AND v.hora_partida > %s
          AND EXISTS (
              SELECT 1 FROM assento s
              WHERE s.no_serie = v.no_serie
              AND NOT EXISTS (
                  SELECT 1 FROM bilhete b
                  WHERE b.voo_id = v.id
                    AND b.lugar = s.lugar
                    AND b.no_serie = s.no_serie
              )
          )
        ORDER BY v.hora_partida
        LIMIT 3
    """
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(q, (partida.upper(), chegada.upper(), now))
        rows = cur.fetchall()
    return jsonify(_as_dicts(rows)), 200

@app.post("/compra/<int:voo_id>/")
def comprar(voo_id: int):
    payload = request.get_json(silent=True)
    if not payload:
        abort(make_response(jsonify(msg="JSON ausente ou inválido"), 400))

    nif = str(payload.get("nif", "")).zfill(9)
    passageiros = payload.get("passageiros", [])
    if not (nif.isdigit() and len(nif) == 9):
        abort(make_response(jsonify(msg="NIF inválido"), 422))
    if not passageiros:
        abort(make_response(jsonify(msg="Lista de passageiros vazia"), 400))

    bilhetes_ids = []
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO venda(nif_cliente, balcao, hora)
                    VALUES (%s, (SELECT partida FROM voo WHERE id=%s), now())
                    RETURNING codigo_reserva
                """, (nif, voo_id))
                reserva = cur.fetchone().codigo_reserva

                for p in passageiros:
                    nome = p.get("nome")
                    if not nome:
                        abort(make_response(jsonify(msg="Nome de passageiro em falta"), 422))
                    classe = p.get("classe", "econ").lower()
                    prim = classe in {"1a", "prime", "prim", "primeira", "first", "true"}
                    preco = 400.0 if prim else 120.0
                    cur.execute("""
                        INSERT INTO bilhete(voo_id, codigo_reserva, nome_passegeiro, preco, prim_classe)
                        VALUES (%s, %s, %s, %s, %s)
                        RETURNING id
                    """, (voo_id, reserva, nome, preco, prim))
                    bilhetes_ids.append(cur.fetchone().id)
    except Exception as e:
        abort(make_response(jsonify(msg="Falha na compra", detalhe=str(e)), 400))

    return jsonify(codigo_reserva=reserva, bilhetes=bilhetes_ids), 201

@app.post("/checkin/<int:bilhete_id>/")
def checkin(bilhete_id: int):
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT voo_id, prim_classe, no_serie
                    FROM bilhete
                    WHERE id = %s FOR UPDATE
                """, (bilhete_id,))
                rec = cur.fetchone()
                if not rec:
                    abort(make_response(jsonify(msg="Bilhete inexistente"), 404))

                voo_id, prim, serie_bilhete = rec.voo_id, rec.prim_classe, rec.no_serie

                if serie_bilhete:
                    return jsonify(msg="Check‑in já realizado", lugar_ja_atribuido=True), 200

                cur.execute("SELECT no_serie FROM voo WHERE id = %s", (voo_id,))
                serie_voo = cur.fetchone().no_serie

                cur.execute("""
                    SELECT lugar FROM assento s
                    WHERE s.no_serie = %s AND s.prim_classe = %s
                      AND NOT EXISTS (
                          SELECT 1 FROM bilhete b
                          WHERE b.voo_id = %s AND b.lugar = s.lugar AND b.no_serie = s.no_serie
                      )
                    LIMIT 1 FOR UPDATE SKIP LOCKED
                """, (serie_voo, prim, voo_id))
                seat = cur.fetchone()
                if not seat:
                    abort(make_response(jsonify(msg="Sem lugares disponíveis"), 409))

                cur.execute("UPDATE bilhete SET lugar = %s, no_serie = %s WHERE id = %s",
                            (seat.lugar, serie_voo, bilhete_id))
    except Exception as e:
        abort(make_response(jsonify(msg="Erro no check‑in", detalhe=str(e)), 400))

    return jsonify(msg="Check‑in concluído", lugar=seat.lugar), 200

@app.get("/estatisticas")
def estatisticas():
    global _last_refresh
    with get_conn() as conn, conn.cursor() as cur:
        if datetime.utcnow() - _last_refresh > timedelta(minutes=1):
            cur.execute("REFRESH MATERIALIZED VIEW CONCURRENTLY estatisticas_voos")
            _last_refresh = datetime.utcnow()
        cur.execute("SELECT * FROM estatisticas_voos ORDER BY hora_partida LIMIT 100")
        rows = cur.fetchall()
    return jsonify(_as_dicts(rows)), 200

@app.get("/estatisticas_voos/<int:voo_id>/")
def estatistica_por_id(voo_id: int):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT * FROM estatisticas_voos WHERE voo_id = %s", (voo_id,))
        row = cur.fetchone()
    if not row:
        abort(404)
    return jsonify(row._asdict()), 200

@app.errorhandler(404)
def _404(_):
    return jsonify(msg="Recurso não encontrado"), 404

if __name__ == "__main__":
    app.run()
