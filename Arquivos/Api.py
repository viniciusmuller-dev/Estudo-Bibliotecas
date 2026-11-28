#Crux Sacra Sit Mihi Lux

from flask import Flask, jsonify, request, render_template
import sqlite3

api = Flask(__name__) 

@api.route("/")

def home():

    return render_template("index.html")

@api.route("/cursos")

def listar_cursos():

    conectar = sqlite3.connect("escola.db")
    conectar.row_factory = sqlite3.Row
    cursor = conectar.cursor()
    cursor.execute("SELECT curso, COUNT(curso) AS alunos_ativos FROM matriculas WHERE situacao = 'CURSANDO' GROUP BY curso ORDER BY alunos_ativos DESC")
    dados = [dict(linha) for linha in cursor.fetchall()]
    conectar.close()

    return jsonify(dados)

@api.route("/matriculas")

def filtrar_matriculas():
    curso = request.args.get("curso")
    turno = request.args.get("turno")
    situacao = request.args.get("situacao")
    aluno = request.args.get("aluno")

    query = "SELECT * FROM matriculas WHERE 1=1"
    valores = []

    if curso:
        query += " AND LOWER(curso) = LOWER(?)"
        valores.append(curso)

    if turno:
        query += " AND LOWER(turno) = LOWER(?)"
        valores.append(turno)

    if situacao:
        query += " AND LOWER(situacao) = LOWER(?)"
        valores.append(situacao)

    if aluno:
        query += " AND LOWER(aluno) LIKE LOWER(?)"
        valores.append(f"%{aluno}%")

    conectar = sqlite3.connect("escola.db")
    conectar.row_factory = sqlite3.Row
    cursor = conectar.cursor()
    cursor.execute(query, valores)
    dados = [dict(linha) for linha in cursor.fetchall()]
    conectar.close()

    return jsonify(dados)

if __name__ == "__main__":

    api.run(debug = True)