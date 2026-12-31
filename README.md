# Piano Findr

Piano Findr est une petite application web Flask qui aide un pianiste à trouver les trois lieux où jouer le mieux adaptés à Paris et dans ses environs proches. L'utilisateur saisit un budget horaire, un arrondissement, un morceau et le tarif qu'il souhaite comparer. L'application filtre les lieux puis les classe avec un barème sur 10.

## Fonctionnement

Les données initiales sont lues dans trois fichiers CSV fournis dans `projetamine/`. Au premier lancement, l'application les importe dans une base SQLite `piano_findr.db`. Les lieux sont ensuite filtrés selon le budget, le prix connu et les restrictions d'accès. Le barème additionne les points du type de piano, de la taille, du prix et de la proximité.

Le score est calculé ainsi :

- Type de piano : jusqu'à 4 points selon la catégorie du morceau.
- Taille : 1 point si la longueur déclarée est d'au moins 180 cm.
- Prix : 3 points pour un lieu gratuit, sinon `3 × (1 - prix / budget)`, avec un minimum de 0.
- Proximité : 2 points dans le même arrondissement, 1 point dans un arrondissement voisin, sinon 0.

Les résultats sont triés du plus haut score au plus bas. En cas d'égalité, les noms sont classés par ordre alphabétique pour rendre le résultat stable.

## Rôle des fichiers

- `app.py` contient l'application Flask, l'initialisation SQLite, l'import CSV, le filtrage, le calcul des scores et les routes.
- `templates/base.html` fournit la structure Bootstrap commune.
- `templates/index.html` contient le formulaire de recherche et les trois meilleures fiches.
- `templates/lieu.html` affiche les informations détaillées d'un lieu.
- `templates/404.html` affiche la page pour une ressource absente.
- `static/styles.css` contient les ajustements visuels.
- `projetamine/lieux.csv` contient les lieux, leurs instruments, leurs prix, leurs horaires et leurs informations de contact.
- `projetamine/morceaux.csv` contient les morceaux et leur catégorie musicale.
- `projetamine/voisins.csv` contient les relations d'arrondissements voisins.
- `projetamine/requirements.md` est la conversion Markdown du cahier des charges fourni.
- `test_app.py` vérifie les filtres, les scores et les cas principaux.

Les commentaires du code indiquent que les données ont été préparées avec Claude et que le barème de départ est également une proposition de Claude. L'application conserve les choix expliqués dans le cahier des charges : elle ne réserve pas, ne crée pas de comptes et ne traite aucun paiement.

## Installation

Depuis Windows PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Puis ouvrir `http://127.0.0.1:5000`.

## Tests

```powershell
python -m unittest -v test_app.py
```
