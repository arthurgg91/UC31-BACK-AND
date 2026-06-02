from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def formulario():
    return render_template("index.html")

@app.route("/inscrever", methods=["POST"])
def inscrever():
    nickname = request.form.get("nickname")
    jogo = request.form.get("jogo")
    email = request.form.get("email")

    if (not nickname or len(nickname) < 4 or
        not jogo or
        not email):
        mensagem = "Preencha todos os campos obrigatórios."
    else:
        mensagem = "Inscrição realizada com sucesso!"

    return f"<h2>{mensagem}</h2><br><a href='/'>Voltar</a>"

if __name__ == "__main__":
    app.run(debug=True)