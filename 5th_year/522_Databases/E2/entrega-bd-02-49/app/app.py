from flask import Flask, jsonify, request
import psycopg2

app = Flask(__name__)


def get_connection():
    try:
        conn = psycopg2.connect(
            dbname="aviacao",
            user="postgres",
            password="postgres",
            host="postgres",
            port=5432
        )
        return conn

    except psycopg2.Error as e:
        return None
    


@app.route("/", methods=['GET'])
def lista_aeroportos():
    conn = get_connection()
    if conn is None:
        return jsonify({"error": "Could not connect to database"}), 400

    try:
        with conn.cursor() as cur:
            cur.execute("SELECT nome, cidade FROM aeroporto;")
            aeroportos = cur.fetchall()
        return jsonify(aeroportos)
    
    except psycopg2.Error as e:
        return jsonify({"error":str(e)}), 400
    
    finally:
        conn.close()


@app.route("/voos/<partida>", methods=['GET'])
def voos_aeroporto(partida):
    conn = get_connection()
    if conn is None:
        return jsonify({"error": "Could not connect to database"}), 400
    
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT CURRENT_TIMESTAMP + INTERVAL '12 hours';")
            data_limite = cur.fetchone()[0]
            cur.execute("""
                        SELECT no_serie, hora_partida, chegada 
                        FROM voo 
                        WHERE voo.hora_partida >= CURRENT_TIMESTAMP AND voo.hora_partida <= %s AND voo.partida = %s;
                        """,
                        (data_limite, partida)
            )
            voos = cur.fetchall()
        
        return jsonify(voos)
    
    except psycopg2.Error as e:
        return jsonify({"error":str(e)}), 400
    
    finally:
        conn.close()


@app.route("/voos/<partida>/<chegada>", methods=['GET'])
def proximos_voos(partida, chegada):
    conn = get_connection()
    if conn is None:
        return jsonify({"error": "Could not connect to database"}), 400

    try:
        with conn.cursor() as cur:
            cur.execute("""
                        SELECT no_serie, id
                        FROM voo
                        WHERE hora_partida >= CURRENT_TIMESTAMP AND partida = %s AND chegada = %s       
                        ORDER BY hora_partida ASC
                        """,
                        (partida, chegada)
            )
            voos = cur.fetchall()

            if not voos:
                return jsonify([])

            no_series = list(set([v[0] for v in voos])) # set dado que mm avião mm capacidade 
            placeholders_ns = ', '.join(['%s'] * len(no_series))
            cur.execute(f"""
                        SELECT no_serie, COUNT(*) AS num_assentos
                        FROM assento
                        WHERE no_serie IN ({placeholders_ns})
                        GROUP BY no_serie
                        """,
                        tuple(no_series))
            assentos = dict(cur.fetchall())
            
            voo_ids = [v[1] for v in voos]
            placeholders_vid = ', '.join(['%s'] * len(voo_ids))
            cur.execute(f"""
                        SELECT id, COUNT(*) AS num_bilhetes
                        FROM bilhete
                        WHERE id IN ({placeholders_vid})
                        GROUP BY id
                        """,
                        tuple(voo_ids))
            bilhetes = dict(cur.fetchall())

            ids = []
            for no_serie, voo_id in voos:
                num_assentos = assentos.get(no_serie, 0)
                num_bilhetes = bilhetes.get(voo_id, 0)
                if num_assentos > num_bilhetes:
                    ids.append(voo_id)
                    if len(ids) == 3:
                        break

            if not ids:
                return jsonify([])

            placeholders_final = ', '.join(['%s'] * len(ids))
            cur.execute(f"""
                        SELECT no_serie, hora_partida
                        FROM voo
                        WHERE id IN ({placeholders_final})
                        """,
                        tuple(ids))
            res = cur.fetchall()

            return jsonify(res)
        
    except psycopg2.Error as e:
        return jsonify({"error":str(e)}), 400
    
    finally:
        conn.close()
                

@app.route("/compra/<voo>", methods=['POST'])
def compra_bilhetes(voo):
    conn = get_connection()
    if conn is None:
        return jsonify({"error": "Could not connect to database"}), 400

    try:
        with conn.cursor() as cur:
            
            cur.execute("SELECT id, no_serie FROM voo WHERE id = %s", (voo,))
            voo_dados = cur.fetchone()
            
            if voo_dados is None:
                return jsonify({"erro":f"Voo {voo} não encontrado."}), 404
            
            voo_id, no_serie = voo_dados

            # Receber dados cliente

            dados_cliente = request.get_json()

            if not dados_cliente:
                return jsonify({"erro": "Pedido inválido."}), 400
            
            nif_cliente = dados_cliente.get("nif_cliente")
            bilhetes = dados_cliente.get("bilhetes", [])

            if not nif_cliente or not isinstance(bilhetes, list):
                return jsonify({"erro": "Dados inválidos: é necessário NIF e lista de bilhetes."}), 400

            # Verificar se é possível inserção sem violar RI-2

            
            cur.execute("""
                        INSERT INTO venda (nif_cliente, hora)
                        VALUES (%s, CURRENT_TIMESTAMP)
                        RETURNING codigo_reserva;
                        """,
                        (nif_cliente,)
                        )
            codigo_reserva = cur.fetchone()[0]

            for b in bilhetes:
                nome_passageiro, classe = b
                preco = 400 if classe else 200

                if not isinstance(classe, bool) or not isinstance(nome_passageiro, str):
                    return jsonify({"erro": "Classe deve ser booleano e nome deve ser um str."}), 400

                cur.execute("""
                            INSERT INTO bilhete (voo_id, codigo_reserva, nome_passegeiro, preco, prim_classe, no_serie)
                            VALUES (%s, %s, %s, %s, %s, %s);
                            """,
                            (voo_id,codigo_reserva,nome_passageiro,preco,classe,no_serie)
                            )
            
            conn.commit()
            return jsonify({"mensagem":"Compra efetuada com sucesso."}), 200
            
    except psycopg2.Error as e:
        conn.rollback()
        return jsonify({"erro": str(e)}), 400

    finally:
        conn.close()    


@app.route("/checkin/<bilhete>", methods=['POST'])
def checkin(bilhete):
    conn = get_connection()
    if conn is None:
        return jsonify({"error": "Could not connect to database"}), 400

    with conn.cursor() as cur:

        cur.execute("SELECT lugar, voo_id, prim_classe, id, no_serie FROM bilhete WHERE id = %s", (bilhete,))
        bilhete = cur.fetchone()

        if bilhete is None:
            return jsonify({"erro":"Bilhete não encontrado"}), 404
        
        lugar, voo_id, classe, id, no_serie = bilhete

        if lugar is not None:
            return jsonify({"erro":"Bilhete já tem o check-in feito."}), 400
        
        
        cur.execute("""
                    SELECT lugar
                    FROM bilhete
                    WHERE voo_id = %s AND prim_classe = %s AND lugar IS NOT NULL; 
                    """,
                    (voo_id, classe)
                    )
        ocupados_classe = cur.fetchall()

        cur.execute("""
                    SELECT lugar
                    FROM assento
                    WHERE no_serie = %s AND prim_classe = %s;
                    """,
                    (no_serie, classe)
                    )
        assentos_classe = cur.fetchall()

        assentos_set = set(assento[0] for assento in assentos_classe)
        ocupados_set = set(lug[0] for lug in ocupados_classe)
        assentos_livres = assentos_set - ocupados_set

        if not assentos_livres:
            return jsonify({"error":"Something has gone wrong."}), 400
        
        lugar_atribuido = next(iter(assentos_livres))

        try:
            cur.execute("""
                        UPDATE bilhete
                        SET lugar = %s
                        WHERE id = %s;
                        """,
                        (lugar_atribuido, id)
                        )
            
            conn.commit()
            return jsonify({"mensagem":"Check-in efetuado com sucesso."}), 200

        except psycopg2.Error as e:
            conn.rollback()
            return jsonify({"error":str(e)}), 400
        
        finally:
            conn.close()



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)