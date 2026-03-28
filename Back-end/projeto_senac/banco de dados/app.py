from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = 'chave_secreta_braba'

# Função para conectar ao banco
def conectar_db():
    conn = sqlite3.connect('usuarios.db')
    return conn

# Criar a tabela se não existir
with conectar_db() as conn:
    conn.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT NOT NULL UNIQUE
        )
    ''')
    # Inserir um usuário de teste (apenas se a tabela estiver vazia)
    conn.execute("INSERT OR IGNORE INTO usuarios (nome, cpf) VALUES ('Admin', '12345678900')")
    conn.commit()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    nome = request.form.get('nome')
    cpf = request.form.get('cpf')

    conn = conectar_db()
    cursor = conn.cursor()
    
    # Verifica se o usuário existe no banco
    cursor.execute("SELECT * FROM usuarios WHERE nome = ? AND cpf = ?", (nome, cpf))
    usuario = cursor.fetchone()
    conn.close()

    if usuario:
        return f"<h1>Bem-vindo, {nome}! Login realizado com sucesso.</h1>"
    else:
        return "<h1>Erro: Nome ou CPF incorretos!</h1>", 401

if __name__ == '__main__':
    app.run(debug=True)