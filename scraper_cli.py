import os
import sys
from pokedex import liste_pokemon, choisir, construire_df, couleurs_principales

n = int(sys.argv[1])
if n < 1 or n > 60:
    raise ValueError("n doit être compris entre 1 et 60")

adresses = liste_pokemon()
choix = choisir(adresses, n)
df = construire_df(choix)
df["couleurs"] = df["image"].apply(couleurs_principales)

os.makedirs("donnees", exist_ok=True)
df.to_csv("donnees/pokemon.csv", index=False)
print(f"{len(df)} Pokémon enregistrés dans donnees/pokemon.csv")