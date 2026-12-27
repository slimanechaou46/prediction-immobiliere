# Prédiction immobilière 🏠

## Présentation
Ce projet permet d'estimer le prix d'une maison à partir de sa surface et de son nombre de chambres.

J'ai réalisé ce projet pour découvrir les bases du Machine Learning avec Python.

## Fonctionnalités
- Saisir la surface d'une maison.
- Indiquer le nombre de chambres.
- Estimer le prix grâce à un modèle de Machine Learning.
- Afficher le résultat sur une page web.
- Vérifier les valeurs saisies.

## Technologies utilisées
- Python
- Pandas
- Scikit-learn
- Flask
- HTML
- CSS

## Modèle utilisé
J'ai utilisé la régression linéaire (Linear Regression).

Le modèle apprend à partir de données d'exemple contenues dans `maisons.csv`.

## Lancer le projet

Installer les bibliothèques :

```bash
pip install pandas scikit-learn flask

## Lancer l'application :
python app.py

Puis ouvrir :

http://127.0.0.1:5000