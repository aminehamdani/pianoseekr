import csv
import sqlite3
from pathlib import Path

from flask import Flask, g, render_template, request


# Donnees de lieux.csv, morceaux.csv et voisins.csv preparees avec Claude,
# bareme de depart propose par Claude.
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "projetamine"
DATABASE = BASE_DIR / "piano_findr.db"

app = Flask(__name__)

TYPE_SCORES = {
    "technique": {"numerique": 3, "droit": 4, "queue": 4},
    "baroque_classique": {"numerique": 1, "droit": 3, "queue": 4},
    "romantique": {"numerique": 0, "droit": 2, "queue": 4},
    "concours": {"numerique": 0, "droit": 1, "queue": 4},
}


# Get or create the SQLite connection shared by this Flask request.
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
# Close the SQLite connection when the Flask request is finished.
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


# Convert a CSV decimal value to a float, or return None when it is missing or invalid.
def decimal(value):
    if value is None or not str(value).strip():
        return None
    try:
        return float(str(value).replace(",", "."))
    except ValueError:
        return None


# Create the SQLite tables and import the CSV data when the tables are empty.
def init_db():
    db = sqlite3.connect(DATABASE)
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS lieux (
            id INTEGER PRIMARY KEY,
            nom TEXT NOT NULL,
            adresse TEXT,
            arrondissement TEXT,
            type_piano TEXT,
            marque TEXT,
            modele TEXT,
            longueur_cm REAL,
            prix_semaine REAL,
            prix_weekend REAL,
            horaires TEXT,
            reservation TEXT,
            acces TEXT,
            contact TEXT,
            fiabilite TEXT,
            source TEXT
        );

        CREATE TABLE IF NOT EXISTS morceaux (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            morceau TEXT NOT NULL,
            compositeur TEXT,
            categorie TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS voisins (
            arrondissement TEXT NOT NULL,
            voisin TEXT NOT NULL,
            PRIMARY KEY (arrondissement, voisin)
        );
        """
    )

    if db.execute("SELECT COUNT(*) FROM lieux").fetchone()[0] == 0:
        with (DATA_DIR / "lieux.csv").open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                db.execute(
                    """
                    INSERT INTO lieux (
                        id, nom, adresse, arrondissement, type_piano, marque, modele,
                        longueur_cm, prix_semaine, prix_weekend, horaires, reservation,
                        acces, contact, fiabilite, source
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        int(row["id"]),
                        row["nom"],
                        row["adresse"],
                        row["arrondissement"].strip(),
                        row["type_piano"].strip().lower(),
                        row["marque"],
                        row["modele"],
                        decimal(row["longueur_cm"]),
                        decimal(row["prix_semaine"]),
                        decimal(row["prix_weekend"]),
                        row["horaires"],
                        row["reservation"],
                        row["acces"],
                        row["contact"],
                        row["fiabilite"],
                        row["source"],
                    ),
                )

    if db.execute("SELECT COUNT(*) FROM morceaux").fetchone()[0] == 0:
        with (DATA_DIR / "morceaux.csv").open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                db.execute(
                    "INSERT INTO morceaux (morceau, compositeur, categorie) VALUES (?, ?, ?)",
                    (row["morceau"], row["compositeur"], row["categorie"]),
                )

    if db.execute("SELECT COUNT(*) FROM voisins").fetchone()[0] == 0:
        with (DATA_DIR / "voisins.csv").open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                db.execute(
                    "INSERT INTO voisins (arrondissement, voisin) VALUES (?, ?)",
                    (row["arrondissement"].strip(), row["voisin"].strip()),
                )

    db.commit()
    db.close()


# Convert a piano description into one of the four categories used by the scoring table.
def normalized_type(type_piano):
    value = (type_piano or "").lower()
    if "queue" in value:
        return "queue"
    if "droit" in value:
        return "droit"
    if "numerique" in value or "numérique" in value:
        return "numerique"
    return "inconnu"


# Filter one location and calculate its score out of 10 for the user's search.
def score_lieu(lieu, category, budget, arrondissement, tariff):
    piano_type = normalized_type(lieu["type_piano"])
    price = lieu[f"prix_{tariff}"]

    if price is None:
        return None
    if price > budget:
        return None

    if "pass recherche" in " ".join(
        filter(None, [lieu["acces"], lieu["reservation"]])
    ).lower():
        return None

    type_score = TYPE_SCORES[category].get(piano_type, 0)

    length_score = 1 if lieu["longueur_cm"] is not None and lieu["longueur_cm"] >= 180 else 0

    price_score = 3 if price == 0 else max(0.0, 3 * (1 - price / budget))

    if lieu["arrondissement"] == arrondissement:
        proximity_score = 2
    else:
        db = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
        is_neighbor = db.execute(
            "SELECT 1 FROM voisins WHERE arrondissement = ? AND voisin = ?",
            (arrondissement, lieu["arrondissement"]),
        ).fetchone()
        db.close()
        proximity_score = 1 if is_neighbor else 0

    total = type_score + length_score + price_score + proximity_score
    return {
        "lieu": lieu,
        "score": round(total, 2),
        "type_score": type_score,
        "length_score": length_score,
        "price_score": round(price_score, 2),
        "proximity_score": proximity_score,
        "price": price,
    }


@app.route("/", methods=["GET", "POST"])
# Display the search form and, after submission, the three best matching locations.
def index():
    db = get_db()
    pieces = db.execute(
        "SELECT id, morceau, compositeur, categorie FROM morceaux ORDER BY morceau"
    ).fetchall()
    districts = db.execute(
        "SELECT DISTINCT arrondissement FROM lieux ORDER BY CAST(arrondissement AS INTEGER)"
    ).fetchall()

    context = {
        "pieces": pieces,
        "districts": districts,
        "budget": "",
        "selected_piece": "",
        "selected_district": "",
        "selected_tariff": "semaine",
        "results": [],
        "error": None,
    }

    if request.method == "POST":
        context["budget"] = request.form.get("budget", "").strip()
        context["selected_piece"] = request.form.get("piece", "").strip()
        context["selected_district"] = request.form.get("district", "").strip()
        context["selected_tariff"] = request.form.get("tariff", "semaine")

        try:
            budget = float(context["budget"].replace(",", "."))
        except ValueError:
            budget = -1

        if budget < 0:
            context["error"] = "Entrez un budget valide positif."
        elif context["selected_piece"] == "" or context["selected_district"] == "":
            context["error"] = "Choisissez un morceau et un arrondissement."
        elif context["selected_tariff"] not in ("semaine", "weekend"):
            context["error"] = "Choisissez un tarif valide."
        else:
            piece = db.execute(
                "SELECT categorie FROM morceaux WHERE id = ?", (context["selected_piece"],)
            ).fetchone()
            if piece is None:
                context["error"] = "Le morceau choisi est introuvable."
            else:
                locations = db.execute("SELECT * FROM lieux").fetchall()
                scored = []
                for lieu in locations:
                    result = score_lieu(
                        lieu,
                        piece["categorie"],
                        budget,
                        context["selected_district"],
                        context["selected_tariff"],
                    )
                    if result is not None:
                        scored.append(result)

                scored.sort(key=lambda item: (-item["score"], item["lieu"]["nom"].lower()))
                context["results"] = scored[:3]

    return render_template("index.html", **context)


@app.route("/lieu/<int:lieu_id>")
# Display the complete details of a location selected from the search results.
def lieu_detail(lieu_id):
    lieu = get_db().execute("SELECT * FROM lieux WHERE id = ?", (lieu_id,)).fetchone()
    if lieu is None:
        return render_template("404.html"), 404
    return render_template("lieu.html", lieu=lieu)


@app.errorhandler(404)
# Render a friendly page when a route or location cannot be found.
def not_found(error):
    return render_template("404.html"), 404


init_db()


if __name__ == "__main__":
    app.run(debug=True)