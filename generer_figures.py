import ast
import os
import pandas as pd
from pokedex import graphe_types, graphe_generations, graphe_regression

df = pd.read_csv("donnees/pokemon.csv")
df["couleurs"] = df["couleurs"].apply(ast.literal_eval)  # le CSV stocke les listes comme du texte

os.makedirs("donnees/figures", exist_ok=True)
graphe_types(df).savefig("donnees/figures/types.png")
graphe_generations(df).savefig("donnees/figures/generations.png")
graphe_regression(df).savefig("donnees/figures/regression.png")
print("Figures enregistrées dans donnees/figures/")