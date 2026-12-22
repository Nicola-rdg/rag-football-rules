# RAG sur les règles du football

Poser une question sur les règles du football en langage courant, et obtenir une réponse tirée du règlement officiel, avec la page.

> Projet en cours : le code n'est pas encore publié.

## Pourquoi ce projet

J'ai joué au football pendant plusieurs années. Je connais donc assez bien les règles pour juger moi-même si une réponse est bonne.

Le sujet est aussi intéressant pour la recherche de texte : un joueur demande « le gardien peut-il prendre une passe à la main ? », mais le règlement ne le dit pas avec ces mots.

## Fonctionnement prévu

1. **Découpage** : le PDF est coupé en passages, en gardant le numéro de page.
2. **Recherche** : la question et les passages sont transformés en vecteurs, et on garde les 5 passages les plus proches.
3. **Réponse** : un modèle de langage répond uniquement à partir de ces passages, cite la page, et dit quand il ne trouve pas.

La recherche est écrite en Python avec NumPy, sans LangChain ni base vectorielle, pour comprendre chaque étape.

## Évaluation

20 questions, avec pour chacune la page attendue. La mesure : combien de fois la bonne page est dans les 5 premiers résultats.

Résultat : à venir.

## Avancement

- [ ] Écrire les 20 questions
- [ ] Extraire et découper le PDF
- [ ] Rechercher les passages
- [ ] Générer la réponse avec la page
- [ ] Mesurer les résultats

## Document utilisé

[Lois du Jeu 2026/27](https://downloads.theifab.com/downloads/lois-du-jeu-202627-pages-simples?l=fr), publiées par l'IFAB. Le PDF n'est pas dans ce dépôt : il faut le télécharger et le placer dans `data/raws/`.
