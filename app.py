from flask import Flask, render_template

app = Flask(__name__)
@app.route("/")
def incio():
    return render_template(
        "index.html",
        Titulo = "Meu site Incrivel",
        mensagem = "Bem-vindo(a)",
        clima = "Ensolarado",
        autor = "Bernardo"
)
if __name__ == "__main__":
    app.run(debug=True)

