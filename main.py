from flask import Flask, request, jsonify
from flask_cors import CORS
import _sqlite3
import hashlib





app = Flask(__name__)
CORS(app)

def get_db():
    return _sqlite3.connect("users.db")

conn = get_db()
cursor = conn.cursor()

cursor.execute("""
            CREATE TABLE IF NOT EXISTS users(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               username TEXT UNIQUE,
               password TEXT )
               """)
conn.commit()
conn.close()

def encriptar(password):
    return hashlib.sha256(password.encode()).hexdigest()

@app.route("/register", methods=['POST'])
def register():
    data = request.json #ligação com JS
    username = data['username'] #puxa o user do JS
    password = encriptar(data['password']) # puxa a senha do JS

    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()
        return jsonify({"message": "Usuário criado com sucesso"})
    except:
        return jsonify({"error": "Usuário já existe"}), 400

@app.route("/login", methods=['POST'])
def login():
    data = request.json #ligação com JS
    username = data['username'] #puxa o user do JS
    password = encriptar(data['password']) # puxa a senha do JS

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password)) #assim não rola SQL injection

    user = cursor.fetchone()
    conn.close()
    if user:
        return jsonify({"message": "Login sucesso"})
    else:
        return jsonify({"error": "Credenciais inválidas"}), 401


if __name__ == '__main__': #site no ar se esse rodar essa pag
    app.run(debug=True)