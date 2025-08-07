import os
import psycopg2
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from flask_cors import CORS

load_dotenv()
app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )

# Crear tabla si no existe
with get_db_connection() as conn:
    with conn.cursor() as cur:
        cur.execute('''
            CREATE TABLE IF NOT EXISTS alumno (
                id SERIAL PRIMARY KEY,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                edad INTEGER NOT NULL
            )
        ''')
        conn.commit()

@app.route('/')
def serve_index():
    return app.send_static_file('index.html')

@app.route('/api/alumnos', methods=['GET'])
def get_alumnos():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM alumno')
    rows = cur.fetchall()
    cur.close()
    conn.close()
    alumnos = [{"id": r[0], "nombre": r[1], "apellido": r[2], "edad": r[3]} for r in rows]
    return jsonify(alumnos)

@app.route('/api/alumnos', methods=['POST'])
def create_alumno():
    data = request.json
    nombre = data.get("nombre")
    apellido = data.get("apellido")
    edad = data.get("edad")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO alumno (nombre, apellido, edad) VALUES (%s, %s, %s) RETURNING id',
                (nombre, apellido, edad))
    alumno_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"id": alumno_id}), 201

@app.route('/api/alumnos/<int:id>', methods=['PUT'])
def update_alumno(id):
    data = request.json
    nombre = data.get("nombre")
    apellido = data.get("apellido")
    edad = data.get("edad")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('UPDATE alumno SET nombre=%s, apellido=%s, edad=%s WHERE id=%s',
                (nombre, apellido, edad, id))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "Alumno actualizado"})

@app.route('/api/alumnos/<int:id>', methods=['DELETE'])
def delete_alumno(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM alumno WHERE id=%s', (id,))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "Alumno eliminado"})

if __name__ == '__main__':
    app.run(debug=True)

