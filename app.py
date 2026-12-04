from flask import Flask, render_template

app = Flask(__name__)
@app.route("/Turma")
def Turma():
    alunos = ["Ana", "Bruno", "Carlos", "Diana", "Paulo"]
    info = {
        "curso": "progamação web",
        "turma": "manha",
        "total": len(alunos)
    }
    return render_template("Turma.html", alunos-alunos, info=info)

if __name__ == "__main__":
    app.run(debug=True)

