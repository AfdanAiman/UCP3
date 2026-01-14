import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "Platform_Streaming_Musik.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_lagu_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS Lagu (
        id_lagu INTEGER PRIMARY KEY AUTOINCREMENT,
        judul_lagu TEXT NOT NULL,
        tanggal_rilis INTEGER NOT NULL
    );''')
    conn.commit()
    conn.close()
def init_Penyanyi_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS Penyanyi (
        id_Penyanyi INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_penyanyi TEXT NOT NULL,
        genre_musik INTEGER NOT NULL
    );''')
    conn.commit()
    conn.close()


@app.route('/')
def index():
    conn = connectdb()
    Lagu = conn.execute("SELECT * FROM Lagu").fetchall()
    conn.close()
    return render_template('index.html', Lagu=Lagu)

@app.route('/')
def index():
    conn = connectdb()
    Penyanyi = conn.execute("SELECT * FROM Penyanyi").fetchall()
    conn.close()
    return render_template('index.html', Penyanyi=Penyanyi)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        judul_lagu = request.form['judul_lagu']
        tanggal_rilis = request.form['tanggal_rilis']
        conn = connectdb()
        conn.execute("INSERT INTO Lagu (judul_lagu, tanggal_rilis) VALUES (?, ?)", (judul_lagu, tanggal_rilis)) 
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nama_penyanyi = request.form['nama_penyanyi']
        tanggal_rilis = request.form['genre_musik']
        conn = connectdb()
        conn.execute("INSERT INTO Penyanyi (nama_penyanyi, genre_musik) VALUES (?, ?)", (nama_penyanyi, tanggal_rilis)) 
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id_lagu):
    conn = connectdb()
    Lagu = conn.execute("SELECT * FROM Lagu WHERE id_lagu = ?", (id_lagu,)).fetchone()
    if not Lagu:
        return "Lagu tidak ditemukan", 404

    if request.method == 'POST':
        judul_lagu = request.form['judul_lagu']
        tanggal_rilis = request.form['tanggal_rilis']
        conn.execute(
            "UPDATE Lagu SET judul_lagu = ?, tanggal_rilis = ? WHERE id_lagu = ?",
            (judul_lagu, tanggal_rilis, id_lagu)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn.close()
    return render_template('edit.html', Lagu=Lagu)
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id_Penyanyi):
    conn = connectdb()
    Penyanyi = conn.execute("SELECT * FROM Lagu WHERE id_Penyanyi = ?", (id_Penyanyi,)).fetchone()
    if not Penyanyi:
        return "Penyanyi tidak ditemukan", 404

    if request.method == 'POST':
        nama_Penyanyi = request.form['nama_penyanyi']
        genre_musik = request.form['genre_musik']
        conn.execute(
            "UPDATE Penyanyi SET nama_penyanyi = ?, genre_musik = ? WHERE id_Penyanyi = ?",
            (nama_Penyanyi, genre_musik, id_Penyanyi)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn.close()
    return render_template('edit.html', Penyanyi=Penyanyi)


@app.route('/delete/<int:id_lagu>')
def delete(id_lagu):
    conn = connectdb()
    conn.execute("DELETE FROM Lagu WHERE id_lagu = ?", (id_lagu,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))
@app.route('/delete/<int:id_Penyanyi>')
def delete(id_Penyanyi):
    conn = connectdb()
    conn.execute("DELETE FROM Penyanyi WHERE id_Penyanyi = ?", (id_Penyanyi,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_lagu_db()
    init_Penyanyi_db()
    app.run(host='0.0.0.0', port=6007, debug=True)
