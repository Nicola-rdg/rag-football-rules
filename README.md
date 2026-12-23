# RAG sur les règles du football

Poser une question sur les règles du football en langage courant, et obtenir une réponse tirée du règlement officiel, avec la page.

## Pourquoi ce projet

J'ai joué au football pendant plusieurs années. Je connais donc assez bien les règles pour juger moi-même si une réponse est bonne.

Le sujet est aussi intéressant pour la recherche de texte : un joueur demande « le gardien peut-il prendre une passe à la main ? », mais le règlement ne le dit pas avec ces mots.

## Fonctionnement

1. **Découpage** : une page du PDF = un passage, avec son numéro. Les pages presque vides sont ignorées, il reste 202 passages.
2. **Recherche** : la question et les passages sont transformés en vecteurs avec `multilingual-e5-small`, et on garde les 5 passages les plus proches.
3. **Réponse** : un modèle local (`ministral-3:3b`, avec Ollama) reçoit ces passages. Il a pour consigne de répondre uniquement avec eux, de citer la page et de dire quand il ne trouve pas.

La recherche est écrite en Python avec NumPy, sans LangChain ni base vectorielle, pour comprendre chaque étape.

## Installation

Il faut [uv](https://docs.astral.sh/uv/) et [Ollama](https://ollama.com/).

1. Télécharger le PDF (lien en bas de page) et l'enregistrer sous `data/raw/lois-du-jeu-2026-27.pdf`.
2. Lancer ces commandes depuis la racine du projet :

```
uv sync
ollama pull ministral-3:3b
uv run src/build_index.py
```

## Utilisation

```
uv run src/main.py       # poser une question
uv run src/evaluate.py   # évaluer le retrieval
```

## Évaluation du retrieval

Pour l'instant, seule la recherche des pages (le retrieval) est évaluée. Les réponses du modèle ne le sont pas encore.

Le test contient 20 questions, avec pour chacune la ou les pages attendues, et 40 variantes : les mêmes questions posées avec d'autres mots. La recherche renvoie 5 pages par question.

| Score du retrieval (top 5) | Questions | Variantes |
|---|---|---|
| Au moins une bonne page trouvée | **13/20** | **23/40** |
| Recall | 0,59 | 0,54 |
| Precision | 0,15 | 0,15 |

- **Recall** : part des pages attendues qui sont trouvées.
- **Precision** : part des 5 pages trouvées qui sont attendues. Elle est forcément basse : il n'y a souvent qu'une page attendue, donc le maximum possible sur ce test est 0,29.

Limites déjà vues :

- Le résultat dépend beaucoup des mots utilisés. Avec « le ballon touche l'arbitre », la bonne page est trouvée. Avec « la balle percute l'arbitre », elle ne l'est plus.
- Une page contient souvent plusieurs règles, donc une règle précise peut être mal représentée.
- Les pages d'amendements contiennent d'anciennes règles barrées, et la rature disparaît à l'extraction du texte.

## Avancement

- [x] Écrire les 20 questions
- [x] Extraire et découper le PDF
- [x] Rechercher les passages
- [x] Générer la réponse avec la page
- [x] Évaluer le retrieval
- [x] Tester des questions reformulées
- [ ] Évaluer les réponses du modèle
- [ ] Retirer les pages d'amendements
- [ ] Découper par sous-partie plutôt que par page

## Document utilisé

[Lois du Jeu 2026/27](https://downloads.theifab.com/downloads/lois-du-jeu-202627-pages-simples?l=fr), publiées par l'IFAB. Le PDF n'est pas dans ce dépôt : il faut le télécharger et le placer dans `data/raw/`.
