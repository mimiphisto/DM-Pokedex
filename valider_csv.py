import re
import time
from urllib.parse import urljoin

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
import seaborn as sns
from bs4 import BeautifulSoup
from PIL import Image
import os
import streamlit as st

COLONNES = ["numero", "nom", "type", "generation", "taille_m",
            "poids_kg", "image", "texte", "couleurs"]

def valider(chemin):
    """Vérifie que le CSV a les bonnes colonnes et aucune valeur manquante."""
    df = pd.read_csv(chemin)
    if list(df.columns) != COLONNES:
        raise ValueError(f"Colonnes attendues : {COLONNES}")
    if df.isna().sum().sum() > 0:
        raise ValueError("Le CSV contient des valeurs manquantes")
    return df

if __name__ == "__main__":
    import sys
    df = valider(sys.argv[1])
    print(f"CSV valide : {len(df)} lignes")