---
name: scraping-pokemondb
description: Règles à respecter pour récupérer des pages de pokemondb.net sans surcharger le site. À charger avant toute requête web.
---

# Scraping de pokemondb.net

## Règles
- Toutes les requêtes passent par `demander` et `recuperer_page` de `pokedex.py`. Ne fais jamais de `requests.get` directement.
- Une pause de 2 secondes sépare deux requêtes (robots.txt du site). Ne la réduis jamais.
- Chaque requête porte un en-tête `User-Agent` qui identifie le projet.
- Les pages déjà téléchargées sont gardées dans `donnees/pages/`. Un fichier existant n'est jamais retéléchargé.
- Les adresses des fiches viennent de `liste_pokemon()`. Ne les construis pas à la main.
- Maximum 60 Pokémon par exécution. Teste d'abord avec 5.

## En cas d'erreur
- Code 403 ou 429 : arrête immédiatement et préviens l'utilisateur. Ne réessaie pas en boucle.
- Page manquante (`None`) : la fiche est ignorée, c'est le comportement normal de `construire_df`.