import streamlit as st

from pokedex import (liste_pokemon, choisir, construire_df, couleurs_principales,
                     types_separes, graphe_types, graphe_generations,
                     graphe_regression, graphe_palettes)

st.title("Pokédex : du site web aux graphiques")

n = st.sidebar.slider("Nombre de Pokémon", 5, 60, 5)

if st.sidebar.button("Lancer le scraping"):
    with st.spinner("Téléchargement en cours (2 secondes par page)..."):
        adresses = liste_pokemon()
        choix = choisir(adresses, n)
        df = construire_df(choix)
        df["couleurs"] = df["image"].apply(couleurs_principales)
    st.session_state["df"] = df

if "df" in st.session_state:
    df = st.session_state["df"]
    st.dataframe(df)

    st.pyplot(graphe_types(df))
    st.pyplot(graphe_generations(df))
    st.pyplot(graphe_regression(df))

    types_dispo = sorted(types_separes(df)["type"].unique())
    type_choisi = st.selectbox("Type à afficher", types_dispo)
    st.pyplot(graphe_palettes(df, type_choisi))

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Télécharger le CSV", csv, "pokemon.csv", "text/csv")