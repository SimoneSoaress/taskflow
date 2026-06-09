from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
NOME_BANCO = 'banco_tarefas.db'

# Conexão Simples com o SQLite
def conectar_banco():
    conexao = sqlite3.connect(NOME_BANCO)
    conexao.row_factory = sqlite3.Row  # Acessa colunas pelo nome
    return conexao

# Cria a tabela se não existir (na primeira execução)
def inicializar_banco():
    conexao = conectar_banco()
    conexao.execute('''
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT
        )
    ''')
    conexao.commit()
    conexao.close()

# Rota Principal (GET mostra a lista, POST cadastra nova)
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # CREATE: Salva nova tarefa
        titulo = request.form.get('titulo')
        descricao = request.form.get('descricao')
        if titulo:
            conexao = conectar_banco()
            conexao.execute('INSERT INTO tarefas (titulo, descricao) VALUES (?, ?)', (titulo, descricao))
            conexao.commit()
            conexao.close()
        return redirect(url_for('index'))

    # READ: Busca tarefas para listar
    conexao = conectar_banco()
    tarefas = conexao.execute('SELECT * FROM tarefas ORDER BY id DESC').fetchall()
    conexao.close()
    return render_template('index.html', tarefas=tarefas)

# Rota para EDITAR uma tarefa existente (UPDATE)
@app.route('/editar/<int:id_tarefa>', methods=['POST'])
def editar_tarefa(id_tarefa):
    novo_titulo = request.form.get('titulo')
    nova_descricao = request.form.get('descricao')
    
    if novo_titulo:
        conexao = conectar_banco()
        conexao.execute('UPDATE tarefas SET titulo=?, descricao=? WHERE id=?', (novo_titulo, nova_descricao, id_tarefa))
        conexao.commit()
        conexao.close()
    return redirect(url_for('index'))

# Rota para EXCLUIR uma tarefa (DELETE)
@app.route('/deletar/<int:id_tarefa>')
def deletar_tarefa(id_tarefa):
    conexao = conectar_banco()
    conexao.execute('DELETE FROM tarefas WHERE id=?', (id_tarefa,))
    conexao.commit()
    conexao.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    inicializar_banco()
    app.run(debug=True)