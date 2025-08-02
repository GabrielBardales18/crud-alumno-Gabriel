from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    connection = sqlite3.connect('alumno.db')
    connection.row_factory = sqlite3.Row
    return connection

with get_db_connection() as connection:
    connection.execute('' \
    'CREATE TABLE IF NOT EXISTS alumno (' \
    'id INTEGER PRIMARY KEY AUTOINCREMENT,' \
    'nombre TEXT NOT NULL,' \
    'apellido TEXT NOT NULL, ' \
    'edad INTEGER NOT NULL' \
    ')'
    )

    @app.route('/')
    def index():
        connection = get_db_connection()
        alumnos = connection.execute('SELECT * FROM alumno').fetchall()
        connection.close
        return render_template('index.html', alumnos=alumnos)
    
    @app.route('/create', methods=('GET', 'POST'))
    def create():
        if request.method == 'POST':
            nombre = request.form['nombre']
            apellido = request.form['apellido']
            edad = request.form['edad']

            connection = get_db_connection()
            connection.execute('INSERT INTO alumno (nombre, apellido, edad) VALUES (?, ?, ?)', (nombre, apellido, edad))
            connection.commit()
            connection.close()
            return redirect('/')
        return render_template('create.html')
                
@app.route('/update/<int:id>', methods=('GET', 'POST'))
def update(id):
    connection = get_db_connection()
    alumno = connection.execute('SELECT * FROM alumno WHERE id = ?', (id,)).fetchone()

    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']

        connection.execute('UPDATE alumno SET nombre = ?, apellido = ?, edad = ? WHERE id = ?',
                     (nombre, apellido, edad, id))
        connection.commit()
        connection.close()
        return redirect('/')
    connection.close()
    return render_template('update.html', alumno=alumno)

@app.route('/delete/<int:id>')
def delete(id):
    connection = get_db_connection()
    connection.execute('DELETE FROM alumno WHERE id = ?', (id,))
    connection.commit()
    connection.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)