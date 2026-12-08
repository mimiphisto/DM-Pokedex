# DM Python : un Pokédex, du site web aux graphiques

Partie Agentique

Ce projet construit une chaîne complète à partir de [pokemondb.net/pokedex/all](https://pokemondb.net/pokedex/all) :

1. récupération des fiches de Pokémon (`requests`, `BeautifulSoup`) ;
2. construction d'un tableau (`pandas`, `numpy`, `regex`) ;
3. téléchargement des illustrations et mesure de leurs couleurs dominantes (`PIL`) ;
4. graphiques (`matplotlib`, `seaborn`) ;
5. une structure agentique avec une interface `streamlit`.

## Contenu du dépôt

```
.
├── dm_python_s1.ipynb      # le notebook avec les exercices 0 à 18
├── pokedex.py              # toutes les fonctions du notebook, réunies en module
├── scraper_cli.py          # script : scrape N Pokémon et écrit donnees/pokemon.csv
├── valider_csv.py          # script : vérifie le format du CSV
├── generer_figures.py      # script : produit les graphiques dans donnees/figures/
├── app.py                  # interface Streamlit
├── AGENTS.md               # règles communes à tous les agents
├── donnees/
│   ├── pages/              # pages HTML téléchargées (cache)
│   ├── images/             # illustrations des Pokémon
│   ├── figures/            # graphiques produits
│   └── pokemon.csv         # le tableau final
└── .vibe/
    ├── agents/             # configuration des 3 agents (.toml)
    ├── prompts/            # instructions de chaque agent (.md)
    └── skills/             # 3 skills (un dossier avec un SKILL.md chacun)
```

## Installation et lancement

```bash
pip install requests beautifulsoup4 pandas numpy pillow matplotlib seaborn streamlit
```

Chaîne de traitement à la main :

```bash
python3 scraper_cli.py 5                      # 5 Pokémon pour tester (60 maximum)
python3 valider_csv.py donnees/pokemon.csv
python3 generer_figures.py
streamlit run app.py
```

Avec les agents :

```bash
vibe --agent scraper          # puis : « Récupère 5 Pokémon. »
vibe --agent visualisation    # puis : « Génère les figures. »
vibe --agent interface        # puis : « Vérifie que app.py respecte le skill streamlit-app. »
```

On choisit l'agent au lancement, avant le premier message : c'est à ce moment seulement que son prompt est pris en compte.

## Structure agentique

### Principe

Le modèle de langage ne scrape pas, ne calcule pas et ne dessine pas lui-même. Tout le travail est fait par des **scripts Python écrits et testés à la main** (`pokedex.py` et les scripts à la racine). Les agents ont pour rôle de **choisir quel script lancer, avec quels paramètres, et de contrôler le résultat**.

```
Utilisateur
    │
    ├── Agent Scraper ───────── scraper_cli.py ──► donnees/pokemon.csv
    │        │ lit les skills :                         │
    │        │  scraping-pokemon, export-csv          ▼
    │        └── valider_csv.py ◄── contrôle du format
    │
    ├── Agent Visualisation ─── generer_figures.py ──► donnees/figures/*.png
    │        │ lit le skill : export-csv
    │
    └── Agent Interface ─────── app.py (Streamlit)
             │ lit le skill : streamlit-app
```

**Pourquoi des scripts intermédiaires ?** [
    Les scripts intermédiaires permettent de s'arrêter quand il y a une erreur dans le processus et de bien identifier l'origine du problème. Cela permet d'avoir un résultat plus fiable en donnant peu d'autonomie à Vibe qui peut risquer de faire n'importe quoi et de casser le code. C'est donc plus simple à reproduire pour une personne extérieure : elle peut comprendre chaque étape du processus, identifier elle-même où les erreurs éventuelles peuvent se trouver, en n'accordant pas de confiance aveugle à Vibe. 

### Les agents

| Agent | Rôle | Scripts qu'il lance | Pourquoi il existe |
|---|---|---|---|
| **Scraper** | Récupérer les fiches et produire `donnees/pokemon.csv` | `scraper_cli.py`, `valider_csv.py` | Il permet d'isoler le première partie du processus, la seule à faire des requêtes vers une page web. Cela permet de ne pas casser le modèle, puisqu'il a un timeout de 2 secondes et n'a le droit de scraper que 60 Pokémon. Aucune suspicion de bot dangereux pour l'hébergeur du site web donc on peut continuer. Les données qu'ils récupèrent sont stockées et donc plus besoin de faire à nouveau une requête. |
| **Visualisation** | Produire les graphiques à partir du CSV | `generer_figures.py` | Il permet de lire les données déjà validées par l'agent 1, sans avoir à faire de nouvelle requête, ce qui serait lourd. |
| **Interface** | Maintenir l'application Streamlit | `app.py` | Il n'a pas de rôle dans le scraping et la visualisation des données, il permet uniquement de créer l'interface web demandée. Il modifie app.py pour rendre la page web plus ergonomique mais ne touche pas aux données. |

Chaque agent est défini par un fichier `.vibe/agents/<nom>.toml` (outils autorisés, permissions) et un prompt `.vibe/prompts/<nom>.md` (règles de comportement). La commande `bash` est en permission `ask` : l'utilisateur valide chaque exécution.

### Les skills

| Skill | Contenu | Pourquoi il existe |
|---|---|---|
| `scraping-pokemondb` | Règles de politesse : pause de 2 secondes, `User-Agent`, cache sur disque, 60 Pokémon maximum, que faire en cas de code 403 ou 429 | Cela permet d'éviter de récupérer les données pour chaque requête sans être bloqué. La règle est lue à chaque étape du scraping. |
| `export-csv` | Colonnes exactes, types, absence de valeurs manquantes, validation obligatoire | Il permet d'ordonner les données récupérées d'une manière synthétique sous forme d'un tableau, plus simple pour visualiser les données dans les graphiques. |
| `streamlit-app` | Structure imposée de `app.py`, bibliothèques et widgets autorisés | Le skill existe pour garder une interface simple, qui reprend les éléments vus dans le DM. |

### Règles d'évaluation

- 60 Pokémon maximum, 5 pour tester (le site demande 2 secondes entre deux requêtes).
- Un CSV non validé par `valider_csv.py` n'est jamais livré.
- L'export est contraint à un seul format : le CSV décrit dans le skill `export-csv`.
- Les agents n'ont accès qu'aux outils listés dans leur fichier `.toml`.

## Résultats

60 Pokémon ont été récupérés, l'interface streamlit propose un scraping dynamique : entre 5 et 60 Pokémon. L'interface nous affiche le tableau des Pokémon scrapés avec leurs principales caractéristiques, les quatre graphiques qui nous permettent de les comparer entre eux, et enfin la palette de couleur de l'un d'entre eux selon un type que nous pouvons choisir à l'aide d'un menu déroulant. Enfin, le site propose de télécharger le tableau au format csv.

## Utilisation de l'IA

L'énoncé demande les prompts utilisés. Voici les outils utilisés et les messages envoyés.

**Mistral (Le Chat), exercice 3 : suppression des doublons**

> Voici un code pour récupérer toutes les adresses des fiches Pokémon. Je devrais avoir comme résultat 1025 mais j'ai 1029. Explique-moi comment effacer les doublons qui restent.

**Claude, exercices 10 à 18 et partie agentique**

[À COMPLÉTER : liste de tes messages ou résumé de ce que tu as demandé : explication ligne par ligne des exercices, aide au débogage des exercices 14 et 16, conception de la structure agentique, rédaction des fichiers d'agents et de skills.]

Exercice 9 : 
> Voici l'ensemble des fonctions crées pour scraper les données d'un site internet. L'exercice 9 me donne une erreur en identifiant uniquement la page sur "Bulbasaur" et refuse de me traiter la page "Charizard". Aide-moi à identifier dans quelle fonction définie se trouve l'erreur."

Exercice 17 :
> J'ai un exercice en code à faire. Tous les exercices auparavant ont été faits. peux-tu reformuler l'énoncé pour que je comprenne ce que je dois faire s'il te plaît ?"

Exercice Agentique :
> Le dernier exercice du notebook demande de fournir une structure agentique qui peut reprendre les foctions déjà créées. L'énoncé est [...]. Peux-tu m'aider à créer cette structure en me rappelant l'achitecture que cela doit prendre, quoi mettre dans le AGENTS.md et dans les descriptions des sous-agents.

> Peux-tu me donner une structure d'explication pour le README à remplir ?


**Mistral Vibe, pilotage des agents**

Agent scraper > Récupère 5 Pokémon. puis Récupère 60 Pokémon.
Agent visualisation > Génère les figures.
Agent interface streamlit > Vérifie que app.py respecte le skill streamlit-app.
