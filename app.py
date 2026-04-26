from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import sqlite3
from datetime import datetime

app = Flask(__name__, static_folder='.')
CORS(app)

DB_FILE = 'gastos_casal.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS transacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        responsavel TEXT,
        descricao TEXT,
        valor REAL,
        categoria TEXT,
        tipo TEXT, 
        data_hora TEXT
    )''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/transacoes', methods=['GET'])
def get_transacoes():
    try:
        inicio = request.args.get('inicio')
        fim = request.args.get('fim')
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        query = "SELECT * FROM transacoes"
        params = []
        if inicio and fim:
            query += " WHERE date(data_hora) BETWEEN ? AND ?"
            params = [inicio, fim]
        c.execute(query + " ORDER BY date(data_hora) DESC, id DESC", params)
        rows = c.fetchall()
        conn.close()
        return jsonify([{'id': r[0], 'responsavel': r[1], 'descricao': r[2], 'valor': r[3], 'categoria': r[4], 'tipo': r[5], 'data': r[6]} for r in rows])
    except Exception as e:
        return jsonify({"status": "erro", "message": str(e)}), 500

@app.route('/api/transacoes', methods=['POST'])
def add_transacao():
    try:
        data = request.json
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("INSERT INTO transacoes (responsavel, descricao, valor, categoria, tipo, data_hora) VALUES (?,?,?,?,?,?)",
                  (data['responsavel'], data['descricao'], data['valor'], data['categoria'], data['tipo'], data['data_manual']))
        conn.commit()
        conn.close()
        return jsonify({"status": "sucesso"}), 201
    except Exception as e:
        return jsonify({"status": "erro", "message": str(e)}), 500

@app.route('/api/transacoes/<int:id>', methods=['DELETE'])
def delete_transacao(id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM transacoes WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "removido"})

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')