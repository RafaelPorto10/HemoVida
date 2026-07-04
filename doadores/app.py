from flask import Flask, render_template, request, redirect, url_for, session, flash
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'chave_secreta_doadores_2024'

ARQUIVO_DOADORES = 'doadores.json'

# Usuário fixo para login
USUARIO = 'admin'
SENHA = '1234'

def carregar_doadores():
    if os.path.exists(ARQUIVO_DOADORES):
        with open(ARQUIVO_DOADORES, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_doadores(doadores):
    with open(ARQUIVO_DOADORES, 'w', encoding='utf-8') as f:
        json.dump(doadores, f, ensure_ascii=False, indent=2)

@app.route('/', methods=['GET', 'POST'])
def login():
    if 'usuario' in session:
        return redirect(url_for('menu'))
    
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        senha = request.form.get('senha')
        if usuario == USUARIO and senha == SENHA:
            session['usuario'] = usuario
            return redirect(url_for('menu'))
        else:
            flash('Usuário ou senha incorretos!')
    
    return render_template('login.html')

@app.route('/menu')
def menu():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    doadores = carregar_doadores()
    total = len(doadores)
    return render_template('menu.html', total=total)

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        doadores = carregar_doadores()
        novo = {
            'id': len(doadores) + 1,
            'nome': request.form.get('nome'),
            'tipo_sanguineo': request.form.get('tipo_sanguineo'),
            'data_nascimento': request.form.get('data_nascimento'),
            'telefone': request.form.get('telefone'),
            'email': request.form.get('email'),
            'cidade': request.form.get('cidade'),
            'ultima_doacao': request.form.get('ultima_doacao') or 'Nunca doou',
            'data_cadastro': datetime.now().strftime('%d/%m/%Y %H:%M')
        }
        doadores.append(novo)
        salvar_doadores(doadores)
        flash('Doador cadastrado com sucesso!')
        return redirect(url_for('consulta'))
    
    return render_template('cadastro.html')

@app.route('/consulta')
def consulta():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    doadores = carregar_doadores()
    busca = request.args.get('busca', '').lower()
    tipo = request.args.get('tipo', '')
    
    if busca:
        doadores = [d for d in doadores if busca in d['nome'].lower() or busca in d['cidade'].lower()]
    if tipo:
        doadores = [d for d in doadores if d['tipo_sanguineo'] == tipo]
    
    return render_template('consulta.html', doadores=doadores, busca=busca, tipo=tipo)

@app.route('/excluir/<int:id>')
def excluir(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    doadores = carregar_doadores()
    doadores = [d for d in doadores if d['id'] != id]
    salvar_doadores(doadores)
    flash('Doador removido com sucesso!')
    return redirect(url_for('consulta'))

@app.route('/sair')
def sair():
    session.pop('usuario', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
