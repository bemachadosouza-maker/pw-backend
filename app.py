from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
<h1>Exemplos de Rotas Dinamicas</h1>
<ul>
    <li><a href="/aluno/Maria">Testar / aluno/Maria</a></li>
    <li><a href="/aluno/João">Testar / aluno/João</a></li>
    <li><a href="/idade/Ana/16">Testar / idade/ana/16</a></li>
    <li><a href="/idade/Carlos/20">Testar / idade/Carlos/20</a></li>
</ul>
"""

@app.route("/aluno/<nome>")
def aluno(nome):
    return f"<h1>Bem-vindo, {nome}!</h1>"

@app.route("/idade/<nome>/<int:idade>")
def ver_idade(nome, idade):
    if idade >= 18:
        status = "maior idade"
    else:
        status = "menor idade"
    return f"<h1> {nome} tem {idade} anos {status}</h1>"

if __name__ == "__main__":
    app.run(debug=True)