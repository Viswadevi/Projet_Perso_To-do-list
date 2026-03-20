# Importation des modules Flask nécessaires
from flask import Flask, render_template, request, redirect

# Importation du module SQLite pour gérer la base de données
import sqlite3

# Création de l'application Flask
app = Flask(__name__)


# Fonction d'initialisation de la base de données
def init_db():
    # Connexion (ou création) du fichier SQLite "tasks.db"
    conn = sqlite3.connect("tasks.db")

    # Exécution d'une requête SQL pour créer la table si elle n'existe pas
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done BOOLEAN NOT NULL DEFAULT 0,
            category TEXT NOT NULL DEFAULT 'Personnel'
        );
    """)

    # Validation des changements
    conn.commit()

    # Fermeture de la connexion
    conn.close()

# Appel de la fonction pour s'assurer que la base existe au lancement
init_db()

# Route principale : affichage de la liste des tâches
@app.route("/")
def index():
    # Connexion à la base
    conn = sqlite3.connect("tasks.db")

    # Récupération de toutes les tâches sous forme de liste
    tasks = conn.execute("SELECT * FROM tasks").fetchall()

    # Fermeture de la connexion
    conn.close()

    # Envoi des données au template HTML
    return render_template("index.html", tasks=tasks)

# Route pour ajouter une nouvelle tâche
@app.route("/add", methods=["POST"])
def add():
    # Récupération du texte saisi dans le formulaire HTML
    title = request.form["title"]
    category = request.form["category"]

    # Connexion à la base
    conn = sqlite3.connect("tasks.db")

    # Insertion de la nouvelle tâche (done = False par défaut)
    conn.execute("INSERT INTO tasks (title, done, category) VALUES (?, ?, ?)", (title, False, category))

    # Validation de l'insertion
    conn.commit()

    # Fermeture de la connexion
    conn.close()

    # Redirection vers la page principale
    return redirect("/")

# Route pour marquer une tâche comme terminée
@app.route("/done/<int:id>")
def done(id):
    # Connexion à la base
    conn = sqlite3.connect("tasks.db")

    # Mise à jour : done = 1 pour la tâche dont l'id correspond
    conn.execute("UPDATE tasks SET done = 1 WHERE id = ?", (id,))

    # Validation
    conn.commit()

    # Fermeture de la connexion
    conn.close()

    # Retour à la page principale
    return redirect("/")

# Route pour décocher une tâche
@app.route("/undone/<int:id>")
def undone(id):
    # Connexion à la base
    conn = sqlite3.connect("tasks.db")

    # Mise à jour : done = 0 pour la tâche dont l'id correspond
    conn.execute("UPDATE tasks SET done = 0 WHERE id = ?", (id,))

    # Validation
    conn.commit()

    # Fermeture de la connexion
    conn.close()

    # Retour à la page principale
    return redirect("/")

# Route pour supprimer une tâche
@app.route("/delete/<int:id>")
def delete(id):
    # Connexion à la base
    conn = sqlite3.connect("tasks.db")

    # Suppression de la tâche correspondant à l'id
    conn.execute("DELETE FROM tasks WHERE id = ?", (id,))

    # Validation
    conn.commit()

    # Fermeture de la connexion
    conn.close()

    # Retour à la page principale
    return redirect("/")

# Lancement de l'application Flask
if __name__ == "__main__":
    # Mode debug activé (pratique pour le développement)
    app.run(debug=True)
