---
name: streamlit-app
description: Contraintes de construction de l'interface Streamlit du Pokédex. À charger avant de modifier app.py.
---

# Interface Streamlit

## Structure imposée de app.py
1. Imports depuis `pokedex.py` uniquement.
2. Barre latérale : un curseur `st.slider` (5 à 60) et un bouton de lancement.
3. Le scraping se fait derrière le bouton, dans un `st.spinner`.
4. Le tableau est conservé dans `st.session_state` pour survivre aux interactions.
5. Affichage : `st.dataframe`, puis les figures avec `st.pyplot`, puis un `st.selectbox` pour choisir le type des palettes.
6. Sauvegarde : un `st.download_button` qui exporte le CSV au format du skill `export-csv`.

## Interdits
- Pas de calcul ni de scraping écrit dans `app.py` : on appelle `pokedex.py`.
- Pas d'autre bibliothèque d'interface, pas de CSS ou HTML personnalisé.
- Le curseur ne dépasse jamais 60 Pokémon.