Trouve ton piano

Projet final d’Amine pour CS50x (Harvard). À rendre avant le 10 janvier 2027, pour l’ajouter au dossier Louis-le-Grand.

L’idée

Une petite application qui aide un pianiste à trouver où jouer à Paris. Il indique son budget, son arrondissement et le morceau qu’il travaille. L’application propose les 3 lieux les plus adaptés, avec le contact pour réserver.

À ne pas coder : la réservation en ligne, les comptes et les paiements.

Qui fait quoi

L’IA a préparé les données : 22 lieux, 12 morceaux, les arrondissements voisins et une proposition de critères.

Amine écrit le code, choisit les critères définitifs et doit pouvoir expliquer chaque ligne.

Papa aide à réfléchir, imagine les tests avec lui et relit, sans écrire le code. Harvard contrôle les projets et peut retirer un certificat.

Le rôle de l’IA doit être indiqué dans les commentaires du code. Exemple : « Données de lieux.csv, morceaux.csv et voisins.csv préparées avec Claude, barème de départ proposé par Claude. »

Les fichiers fournis

Le barème proposé, sur 10

Exemple : une Ballade de Chopin, 20 € de budget, dans le 9e. Le Studio Harmonie 24 obtient 4 (piano à queue) + 1 (186 cm) + 1,5 (10 € l’heure) + 2 (même arrondissement) = 8,5 sur 10.

Avant de noter, le programme écarte les lieux plus chers que le budget, ceux sans prix connu et ceux réservés à un public particulier (Pass recherche).

Ce qu’une fiche internet ne dit pas

Quand Amine visite un lieu, il peut noter chaque critère de 1 à 5. Ces avis rendraient son projet unique.

Toucher : les touches répondent-elles de façon égale, même en jouant très doucement ?

Répétition : une note rejouée très vite sort-elle à chaque fois ?

Justesse : le piano est-il bien accordé, surtout dans l’aigu ?

Sonorité : les graves sont-ils clairs, les aigus chantent-ils ?

Pédales : sont-elles précises et silencieuses ?

Salle : y a-t-il trop d’écho, du bruit, un siège réglable ?

Les étapes

Lire les trois fichiers CSV en Python.

Filtrer, puis noter les lieux, et afficher les 3 meilleurs avec une phrase d’explication.

Tester. Amine et son père imaginent les cas : aucun résultat, égalité, donnée manquante, saisie absurde.

Appeler les lieux marqués « à confirmer » et corriger le fichier.

En bonus, ajouter une page web avec Flask.

Ce qu’il faut rendre

Le code et les fichiers de données.

Une vidéo de 3 minutes maximum, sur YouTube en « non répertorié ». Elle commence par le titre, son nom, ses identifiants GitHub et edX, sa ville, son pays et la date.

Un fichier README.md d’environ 750 mots : le projet, le rôle de chaque fichier, les choix faits.

Dernier geste : ouvrir son carnet de notes sur cs50.me/cs50x après l’envoi, pour déclencher le certificat gratuit.

Les 22 lieux

Informations trouvées en ligne en décembre 2026. Les prix et horaires peuvent changer : appeler avant de se déplacer. Un parent doit réserver, car l’âge minimum n’a pas été vérifié.

Fichier | Contenu
lieux.csv | 22 lieux : piano, prix, horaires, accès, contact, fiabilité, source
morceaux.csv | 12 morceaux, chacun dans une catégorie
voisins.csv | Les arrondissements qui se touchent, pour mesurer la proximité

Critère | Points | Comment on le calcule
Type de piano | 0 à 4 | Selon le morceau, voir le tableau suivant
Taille du piano | 0 ou 1 | 1 point si le piano fait 180 cm ou plus : graves plus riches, son plus ample
Prix | 0 à 3 | 3 × (1 − prix ÷ budget). Un lieu gratuit a 3 points
Proximité | 0 à 2 | Même arrondissement : 2. Arrondissement voisin : 1. Sinon : 0

Morceau travaillé | Numérique | Droit | À queue
Technique : gammes, études | 3 | 4 | 4
Baroque et classique : Bach, Mozart | 1 | 3 | 4
Romantique : Chopin, Liszt, Mendelssohn | 0 | 2 | 4
Avant un concours | 0 | 1 | 4

N° | Lieu | Arr. | Piano | Prix | Horaires | Accès et contact | Fiabilité
1 | Médiathèque musicale de Paris | 1 | Droit | Gratuit | mar-sam 12h-14h | inscription bibliothèque | bonne
2 | Piano Académie Richelieu | 1 | Droit | 15 €/h | lun mar jeu ven 12h-13h et 17h-20h ; mer 11h-20h | Réservation en ligne, piano-academie.com | bonne
3 | BnF Richelieu - studio de musique | 2 | À queue, quart de queue | Gratuit | lun 14h-18h ; mar-ven 10h-18h ; sam 10h-17h | Pass recherche, 01 53 79 88 62 | à confirmer
4 | Cité des arts - Studio 4 | 4 | Droit, Steinway 2008 | 20,81 €/h | tous les jours 10h-minuit | inscription, espaces@citedesartsparis.fr | bonne
5 | Cité des arts - Palier 2 | 4 | Droit, Pleyel 1967 | 12,26 €/h | tous les jours 10h-22h | inscription, espaces@citedesartsparis.fr | bonne
6 | Cité des arts - Studio 3 | 4 | À queue, Schimmel quart de queue 1985 | 33,99 €/h | tous les jours 10h-minuit | inscription, espaces@citedesartsparis.fr | bonne
7 | Bibliothèque André Malraux | 6 | Droit | Gratuit | jeu 16h45-18h45 | inscription bibliothèque | bonne
8 | Steinway & Sons Paris | 7 | Type à demander, Steinway | 25 €/h | mar-sam 11h-19h | Réservation par téléphone, 01 45 48 01 44 | à confirmer
9 | Octave & Arpège | 8 | Droit | 12 €/h | À demander | Réservation en ligne, izyshow.com | bonne
10 | Bibliothèque Louise Walser-Gaillard | 9 | Droit | Gratuit | À demander | inscription bibliothèque | bonne
11 | La Conciergerie Piano Studio | 9 | À queue, Yamaha C1, 161 cm | 12 €/h (week-end 15 €) | tous les jours 8h-21h | Réservation en ligne, 06 84 49 90 16 | bonne
12 | Studio Harmonie 24 | 9 | À queue, Yamaha G3 (1975), 186 cm | 10 €/h | 24h/24 | Réservation en ligne, studioharmonie24.fr/contact | bonne
13 | Médiathèque Jean-Pierre Melville | 13 | Numérique, Kawai et Roland | Gratuit | À demander | inscription bibliothèque | bonne
14 | Cité universitaire - Grand Studio | 14 | À queue | À demander | lun-ven 10h-22h ; sam-dim 11h-19h | inscription, 01 58 40 83 14 | à confirmer
15 | Médiathèque Marguerite Yourcenar | 15 | Numérique, Kawai KDP-90 | Gratuit | À demander | inscription bibliothèque | bonne
16 | Piano Académie Scheffer | 16 | Droit | 15 €/h | lun mar jeu ven 12h-13h et 17h-20h ; mer 11h-20h | Réservation en ligne, piano-academie.com | bonne
17 | L'Accord Parfait | 18 | À queue, Yamaha C5, 200 cm | 16 €/h (week-end 22 €) | tous les jours 8h-19h | Réservation en ligne, studiolaccordparfait.com | bonne
18 | Studio Cavallotti | 18 | À queue, Yamaha C3, 186 cm | 10 €/h | tous les jours 9h-22h | Réservation en ligne, 06 07 91 87 52 | bonne
19 | Studio Pers | 18 | À queue, Yamaha G1, 161 cm | 10 €/h | tous les jours 8h-19h | Réservation en ligne, studiolaccordparfait.com | bonne
20 | Studio rue des Poissonniers | 18 | À queue, Yamaha quart de queue | 18 €/h | tous les jours 8h-22h | Réservation en ligne, izyshow.com | bonne
21 | Médiathèque Marguerite Duras - auditorium | 20 | À queue, Yamaha quart de queue | Gratuit | mar et jeu 13h-14h30 | inscription bibliothèque | bonne
22 | Studios 7ème Ciel | Malakoff | À queue, Yamaha C7, 227 cm | 18 €/h | À demander | Réservation en ligne, studios7emeciel.com | bonne