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


def demander(url, stream=False):
    """Envoie la requête après une pause ; renvoie la réponse, ou None."""
    #... à remplir
    time.sleep(2)
    r = requests.get(url, headers={"User-Agent" : 'Anna, promis je fais un dm'}, timeout=2, stream=stream)
    if r.status_code == 200:
        return r
    else:
        print(f"Erreur {r.status_code} pour l'URL : {url}")
        return None

def recuperer_page(url, chemin):
    """Renvoie le HTML de url (texte), en le gardant dans le fichier chemin."""
    #...à remplir
    if os.path.exists(chemin): # si le fichier existe
        with open(chemin, "r", encoding="utf-8") as f: # on l'ouvre en lecture uniquement
            html = f.read()
    else: # sinon
        r = demander(url) # on demande la page
        if r is None:
            return None
        html = r.text # et on crée le fichier
        dossier = os.path.dirname(chemin) #les 3 lignes doivent corriger les erreurs que j'ai eues à l'exercice 9, car le code trouvait les informations pour Bulbasaur
        if dossier :
            os.makedirs(dossier,exist_ok=True)
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(html) # et on écrit le html dedans

    return html # pour renvoyer le html

def liste_pokemon():
    """Renvoie les adresses des fiches, sans doublon, dans l'ordre du Pokédex."""
    url_all = 'https://pokemondb.net/pokedex/all'
    html_all = recuperer_page(url_all, "all_pokemon.html")
    if html_all is None:
        return None
    soup_all = BeautifulSoup(html_all, 'html.parser')
    tableau = soup_all.find("table")  # On récupère le tableau des Pokémon
    liens = tableau.find_all('a')     # On récupère uniquement ses liens
    adresses = []
    for lien in liens:
        href = lien.get("href")
        if href and href.startswith("/pokedex/"):
            adresse = urljoin("https://pokemondb.net", href)
            if adresse not in adresses:
                adresses.append(adresse)
    return adresses

def choisir(adresses, n):
    """Renvoie n adresses régulièrement espacées."""
    ... # à remplir
    positions = np.linspace(0, len(adresses) - 1, n, dtype=int)  # on utilise np.linspace pour créer un tableau de positions espacées régulièrement
    selection = [] # on crée une liste vide pour stocker les adresses sélectionnées
    for position in positions : # on parcourt les positions
        selection.append(adresses[position]) # on ajoute l'adresse correspondante à la liste selection
    return selection # on renvoie la liste des adresses sélectionnées

def page(url):
    """Renvoie la fiche sous forme de soupe, ou None."""
    ... # à remplir
    nom = url.rstrip("/").split("/")[-1] + ".html"
    chemin = os.path.join("pages", nom) #ligne ajoutée après une erreur dans l'exercice 9
    html_page = recuperer_page(url, nom) # on récupère le html de la page et on le stocke dans un nouveau fichier bulbasaur.html

    if html_page is None:
        return None

    soup = BeautifulSoup(html_page, 'html.parser')
    return soup

def telecharger_image(soup, chemin):
    """Télécharge l'illustration principale dans chemin (PNG) ; renvoie le chemin, ou None."""
    ... # à remplir
    if os.path.exists(chemin):
        return str(chemin)
    main = soup.find("main") # on récupère la balise main de la page
    if main is None:
        return None
    img = main.find("img") # on récupère la balise img de la page
    if img is None:
        return None
    adresse_de_l_image = img.get("src") # on récupère l'attribut src de la balise img pour pouvoir la lire et la télécharger
    if adresse_de_l_image is None:
        return None
    r = demander(adresse_de_l_image, stream=True)
    if r is None:
        return None
    im = Image.open(r.raw) # on ouvre l'image avec PIL
    dossier = os.path.dirname(chemin)
    if dossier:
        os.makedirs(dossier, exist_ok=True) # ligne rajoutée car ça ne fonctionnait pas dans l'exercice 9
    im.save(chemin, format="PNG") # on sauvegarde l'image
    return str(chemin) # on renvoie le chemin de l'image sous forme de texte

def extraire_texte(soup):
    """Renvoie les paragraphes d'introduction, réunis en une seule chaîne."""
    ... # à remplir
    main = soup.find("main") # permet de récupérer la balise main de la page
    paragraphes = main.find_all("p", recursive = False) #permet de récupérer les balises "p" sous main sans aller regarder dans les sous-balises (mon frère m'a aidée pour le recursive = False)
    texte = " ".join(p.get_text (" ", strip=True) for p in paragraphes) # on récupère le texte en chaîne de caractères puis on ajoute des espaces avec ".join"
    return texte

def extraire_generation(texte):
    """Renvoie le numéro de génération (int), ou None."""
    ... # à remplir
    resultat = re.search(r"Generation (\d+)", texte) #on cherche le 1 dans le texte après Generation tq entier positif, les parenthèses servent à récupérer le nombre tout seul (je ne l'avais pas mis au début et le résultat était donc (None None))
    if resultat is None :
        return None

    return int(resultat.group(1)) # renvoie un entier d'après le numéro récupéré entre les parenthèses dans resultat. .group sert à isoler le nombre

def extraire_nombre(texte):
    """« 6.9 kg (15.2 lbs) » devient 6.9 ; nan si aucun nombre."""
    ... # à remplir
    poids = re.search(r"(\d+(?:\.\d+)?)\s*kg", texte) # on récupère le nombre et le kg, j'ai regardé sur internet pour la loi regex pour récupérer le float

    if poids is None :
        return np.nan # renvoie une valeur manquante si le poids n'est pas indiqué (si None)
    else :
        return float(poids.group(1)) # si le poids est indiqué, on renvoie la masse sous la forme d'un float

def extraire_fiche(url):
    """Renvoie un dictionnaire pour un Pokémon, ou None si la page manque."""
    ... # à remplir
    
    soup = page(url)
    if soup is None :
        return None
    else :
        nom = soup.find("h1").get_text(strip=True) #récupérer le nom du Pokémon
        texte = extraire_texte(soup) # récupérer le texte de la fiche, on utilise une fonction déjà écrite
        generation = extraire_generation(texte) # récupérer la génération du Pokémon, on utilise une fonction déjà écrite
        tableaux = soup.find_all("table", class_ = "vitals-table") #on va chercher les informations contenues dans la balise table puis classe "vitals-table"

        donnees = {} # on crée un dictionnaire vide dans lequel on va ajouter les clés numero, nom, type, generation, taille_m, poids_kg, image, texte

        for tableau in tableaux : # on récupère les données des tableaux
            for ligne in tableau.find_all("tr"): # pour chaque ligne de la sous-balise indique "tr", on va chercher des éléments
                th = ligne.find("th") # on cherche "th"
                td = ligne.find("td") # on cherche "td"

                if th is not None and td is not None:
                    cle = th.get_text(" ", strip=True)

                    if cle not in donnees:
                        donnees[cle] = td

    # Numéro national
    numero_texte = donnees["National №"].get_text(strip=True)
    numero = int(re.search(r"\d+", numero_texte).group())

    # Types : on rassemble les noms avec
    types = donnees["Type"].find_all("a")
    type_pokemon = "/".join(t.get_text(strip=True) for t in types)

    # Taille
    taille_texte = donnees["Height"].get_text(" ", strip=True)
    taille = float(re.search(r"\d+(?:\.\d+)?", taille_texte).group())

    # Poids
    poids_texte = donnees["Weight"].get_text(" ", strip=True)
    poids = extraire_nombre(poids_texte)

    # Image
    nom_fichier = url.split("/")[-1] + ".png"
    chemin = "donnees/images/" + nom_fichier
    image = telecharger_image(soup, chemin)

    return {
        "numero": numero,
        "nom": nom,
        "type": type_pokemon,
        "generation": generation,
        "taille_m": taille,
        "poids_kg": poids,
        "image": image,
        "texte": texte
    }

def construire_df(adresses):
    """Une ligne par Pokémon."""
    ... # à remplir
    fiches = [] #on crée une liste fiche pour y stocker les informations pour les Pokémons
    for adresse in adresses : #on récupère chaque adresse
        fiche = extraire_fiche(adresse) #on observe fiche frâce à la fonction fiche

        if fiche is not None : # si fiche ne renvoie pas None, on garde la liste et on y ajoute les éléments
            fiches.append(fiche)
        
    df = pd.DataFrame(fiches)   #on crée un tableau à partir de la liste fiches
    return df 

def couleurs_principales(chemin, k=3, n=32, ecart=60, fond=240):
    """Renvoie au plus k couleurs RGB, éloignées les unes des autres, sans le fond blanc."""
    im = Image.open(chemin).convert("RGB") #ouvre l'image et la convertit au format RGB
    im.thumbnail((100, 100)) # redimensionne et garde le ratio de l'image
    comptes = im.quantize(colors=n).convert("RGB").getcolors() # quantize regroupe les couleurs en 32 (valeur de n donnée dans la def de la fonction), convert transforme en pixels RGB et getcolors nous donne les couleurs avec leurs nombres de pixels ?
    comptes.sort(reverse=True) # trie les couleurs du plus grand au plus petit nombre de pixels
    couleurs = [] # on crée une liste vide qu'on remplit par la suite
    for nombre, c in comptes: # on parcourt les couleurs 
        c = np.array(c) # on transforme le tuple en array numpy pour faire des calculs
        if c.min() > fond: # si la couleur la plus petite est supérieure au fond (240 def dans la fonction )on continue
            continue
        if all(np.linalg.norm(c - g) > ecart for g in couleurs): # si la différence entre la couleur et g est supérieur à l'écart (60), on ajoute c à la liste couleurs
            couleurs.append(c)
        if len(couleurs) == k: # si le compte de la couleur est égal à k (3) on arrête
            break
    return [c.tolist() for c in couleurs] # on renvoie l'array numpy en tableau

def types_separes(df):
    """Une ligne par couple (Pokémon, type)."""
    ... # à remplir

    return df.assign(type=df["type"].str.split("/")).explode("type") # on transforme chaque case en liste et on crée une ligne par élément de la liste

def graphe_types(df):
    ... # à remplir
    df_types = types_separes(df) # on crée une nouvelle variable qui sépare les types pour compter les types individuellement
    comptes = df_types["type"].value_counts() # on compte le nombre de types
    fig, ax = plt.subplots(figsize=(10,5)) # on crée le graphique aux dimensions 10;5
    ax.barh(comptes.index, comptes.values) # on crée un graphique en barre car c'est ce qui est attendu, on prend les noms de types et le nombre de fois qu'ils apparaissent
    ax.invert_yaxis() # on met le plus fréquent en haut
    ax.set_title ("Les types les plus courants") # on met un titre
    ax.set_xlabel("Type") # on met la légende
    ax.set_ylabel("Nombre de Pokémon") #on met la légende
    

    return fig 

def graphe_generations(df):
    ... # à remplir
    comptes = df["generation"].value_counts().sort_index() #on compte les générations et on les trie
    fig, ax = plt.subplots(figsize=(8,3))
    ax.bar(comptes.index, comptes.values) #on crée le graphique
    ax.set_title("Pokémon de l'échantillon par génération")
    ax.set_xlabel("Génération")
    ax.set_ylabel("Nombre")
    return fig

def graphe_regression(df):
    ... # à remplir
    fig, axes = plt.subplots(1,2, figsize = (10,5)) # on crée deux graphiques côte à côte et on crée leurs dimensions
    # Graphique 1
    sns.regplot(data = df, x ="taille_m", y ="poids_kg", ax=axes[0])
    axes[0].set_title("Poids selon la taille")
    axes[0].set_xlabel("Taille (m)")
    axes[0].set_ylabel("Poids (kg)")

    # Graphique 2
    #pour créer le second graphique, il faut ajouter log, donc je suppose qu'il faut créer une nouvelle variable pour le prendre en compte
    df_log = df.assign(log_taille=np.log10(df["taille_m"]), log_poids=np.log10(df["poids_kg"])) #on crée une nouvelle variable dans laquelle on calcule le logarithme pour la taille et le poids 
    sns.regplot(df_log, x= "log_taille", y= "log_poids", ax=axes[1])
    axes[1].set_title("Poids selon la taille (échelle log)")
    axes[1].set_xlabel("log10(taille en m)")
    axes[1].set_ylabel("log10(poids en kg)")
    return fig

def graphe_palettes(df, type_choisi, n=6):
    # On récupère les données dans le tableau
    df_types = types_separes(df) # on crée une nouvelle variable qui utilise la fonction types_separes pour déterminer un type à étudier
    selection = df_types[df_types["type"] == type_choisi].head(n) # on crée une variable pour sélectionner le nombre de Pokémon à étudier parmi les plus fréquents ?
    nb = len(selection)

    # On crée la figure qui est en fait un tableau
    fig, axes = plt.subplots(2, nb, figsize=(2 * nb, 4), squeeze=False)

    # On remplit la figure
    for j, (nom, image, couleurs) in enumerate(zip(selection["nom"], selection["image"], selection["couleurs"])):
        # Ligne du haut : l'image du Pokémon
        axes[0, j].imshow(Image.open(image)) # affiche l'image en première ligne du tableau
        axes[0, j].set_title(nom, fontsize=9)
        axes[0, j].axis("off")
        # Ligne du bas : la palette de couleurs
        palette = np.array([couleurs], dtype=np.uint8) # on transforme la liste des 3 couleurs en une image de 1x3 pixels
        axes[1, j].imshow(palette)
        axes[1, j].axis("off") # retire les axes

    fig.suptitle(f"Palettes des Pokémon de type {type_choisi}")
    return fig