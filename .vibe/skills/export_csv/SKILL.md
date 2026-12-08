---
name: export-csv
description: Format exact du fichier donnees/pokemon.csv et façon de le valider. À charger avant d'écrire, lire ou modifier le CSV.
---

# Format du CSV

Fichier : `donnees/pokemon.csv`, encodage UTF-8, séparateur virgule, sans colonne d'index (`index=False`).

Colonnes, dans cet ordre exact :

| Colonne | Contenu |
|---|---|
| numero | entier |
| nom | texte |
| type | texte, types séparés par `/` (ex. `Fire/Flying`) |
| generation | entier |
| taille_m | nombre décimal |
| poids_kg | nombre décimal |
| image | chemin du PNG |
| texte | texte d'introduction |
| couleurs | liste de 3 couleurs RGB, stockée comme texte |

## Règles
- N'ajoute, ne supprime et ne renomme aucune colonne.
- Aucune valeur manquante.
- Pour relire `couleurs`, utilise `ast.literal_eval`.
- Après chaque écriture, lance `python valider_csv.py donnees/pokemon.csv`. Un CSV non validé n'est jamais livré.