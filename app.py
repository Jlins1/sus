from flask import Flask, render_template, request
from sklearn.tree import DecisionTreeClassifier

app = Flask(__name__)

X = [
    [1,1,1,1],
    [1,1,0,1],
    [0,0,1,0],
    [1,1,1,0],
    [0,0,0,0],
    [1,0,1,1],
    [0,1,0,0]
]

y = ["Gripe","Gripe","Não Gripe","Gripe","Não Gripe","Gripe","Não Gripe"]

modelo = DecisionTreeClassifier()
modelo.fit(X, y)

@app.route("/", methods=["GET","POST"])
def index():
    resultado = ""
    if request.method == "POST":
        febre = int(request.form["febre"])
        dorCorpo = int(request.form["dorCorpo"])
        tosse = int(request.form["tosse"])
        dorGarganta = int(request.form["dorGarganta"])

        entrada = [[febre, dorCorpo, tosse, dorGarganta]]
        resultado = modelo.predict(entrada)[0]

    return render_template("index.html", resultado=resultado)

app.run(debug=True)