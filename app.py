from flask import Flask, render_template, request
import pandas as pd
from sklearn.linear_model import LinearRegression

app = Flask(__name__)
# Charger les données
maisons = pd.read_csv("maisons.csv")

# Choisir les caractéristiques
X = maisons[["surface", "chambres"]]
y = maisons["prix"]

# Créer et entraîner le modèle
modele = LinearRegression()
modele.fit(X, y)
@app.route("/")
def accueil():
    return render_template("index.html")
@app.route("/predire", methods=["POST"])
def predire():
    surface = float(request.form["surface"])
    chambres = int(request.form["chambres"])

    if surface <= 0 or chambres <= 0:
       return render_template("index.html", erreur="Veuillez entrer des valeurs positives.")

    nouvelle_maison = pd.DataFrame(
        [[surface, chambres]],
        columns=["surface", "chambres"]
    )

    prix = modele.predict(nouvelle_maison)

    return render_template("index.html", prediction=round(prix[0], 2))
if __name__ == "__main__":
    app.run(debug=True)