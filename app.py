from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

base_donnees = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="parapharmacie"
)

curseur = base_donnees.cursor(dictionary=True)

@app.route("/")
def accueil():
    return render_template("accueil.html")

# ---------------- UTILISATEURS ----------------
@app.route("/utilisateurs", methods=["GET", "POST"])
def utilisateurs():
    if request.method == "POST":
        nom = request.form["nom"]
        email = request.form["email"]

        curseur.execute(
            "INSERT INTO users (name, email) VALUES (%s, %s)",
            (nom, email)
        )
        base_donnees.commit()
        return redirect("/utilisateurs")

    curseur.execute("SELECT * FROM users")
    utilisateurs = curseur.fetchall()
    return render_template("utilisateurs.html", utilisateurs=utilisateurs)

# ---------------- PRODUITS ----------------
@app.route("/produits", methods=["GET", "POST"])
def produits():
    if request.method == "POST":
        nom = request.form["nom"]
        prix = request.form["prix"]
        stock = request.form["stock"]

        curseur.execute(
            "INSERT INTO products (name, price, stock) VALUES (%s, %s, %s)",
            (nom, prix, stock)
        )
        base_donnees.commit()
        return redirect("/produits")

    curseur.execute("SELECT * FROM products")
    produits = curseur.fetchall()
    return render_template("produits.html", produits=produits)

# ---------------- COMMANDES (JOIN) ----------------
@app.route("/commandes")
def commandes():
    curseur.execute("""
        SELECT orders.id, users.name AS client, orders.order_date
        FROM orders
        JOIN users ON orders.user_id = users.id
    """)
    commandes = curseur.fetchall()
    return render_template("commandes.html", commandes=commandes)

if __name__ == "__main__":
    app.run(debug=True)
