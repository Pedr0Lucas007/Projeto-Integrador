from flask import Flask, request, jsonify, render_template
import psycopg2

app = Flask(__name__, static_folder="static", template_folder="templates")

def conexao():
    return psycopg2.connect(
        host="localhost",
        database="projeto_sorveteria",
        user="postgres",
        port="5432"
        password="@07082007Plam"
    )

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/produto", methods=["GET"])
def listar():
    conn = conexao()
    cur = conn.cursor()
    cur.execute("SELECT id, nome, preco, tipo FROM produto ORDER BY id")
    dados = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(dados)

@app.route("/api/produto", methods=["POST"])
def adicionar():
    data = request.json
    nome = data["nome"]
    preco = data["preco"]
    tipo = data["tipo"]

    conn = conexao()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO produto (nome, preco, tipo) VALUES (%s, %s, %s)",
        (nome, preco, tipo)
    )
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True)