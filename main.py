
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Lire les données
maisons = pd.read_csv("maisons.csv")

# Caractéristiques des maisons
X = maisons[["surface", "chambres"]]

# Prix à prédire
y = maisons["prix"]

# Séparer les données
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Créer le modèle
modele = LinearRegression()

# Entraîner le modèle
modele.fit(X_train, y_train)
# Faire des prédictions sur les données de test
predictions = modele.predict(X_test)

# Calculer l'erreur moyenne
erreur = mean_absolute_error(y_test, predictions)

print("Erreur moyenne :", erreur, "euros")

print("Notre modèle a appris !")
# Nouvelle maison
nouvelle_maison = pd.DataFrame([[100, 4]], columns=["surface", "chambres"])

# Prédire le prix
prix = modele.predict(nouvelle_maison)

print("Prix estimé :", prix[0], "euros");
import matplotlib.pyplot as plt

plt.scatter(maisons["surface"], maisons["prix"])

plt.xlabel("Surface (m²)")
plt.ylabel("Prix (€)")
plt.title("Prix des maisons selon leur surface")

plt.show()