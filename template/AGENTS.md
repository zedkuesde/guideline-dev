# AGENTS.md

Fichier relu et validé par Lucas. Court par construction : n'y mettre que ce que l'agent ne peut pas déduire du code. Limite indicative : 60 lignes.

## Projet

- Objectif et périmètre : voir `PITCH.md`. En cas de doute sur ce qui est dans le MVP, `PITCH.md` fait foi.
- [À TRANCHER] Stack et versions : ...

## Commandes

- Installer : [À TRANCHER] `...`
- Tests : [À TRANCHER] `...`
- Lint / types : [À TRANCHER] `...`
- Lancer en local : [À TRANCHER] `...`

## Documents du projet

- `PITCH.md` : problème, MVP, hors-périmètre.
- `CONTRATS.md` : entrées, sorties et règles de chaque fonction ou module, avec un exemple réel.
- `FEUILLE_DE_ROUTE.json` : exigences par jalon. Seul `passes` peut être modifié, et seulement après une vérification réellement exécutée.
- `DECISIONS/` : décisions durables, indexées dans `DECISIONS/README.md`. Une règle métier n'existe qu'à cet endroit : ailleurs, on cite son identifiant (ex. D-0003), on ne la recopie pas.
- `plans/` : plans jetables, supprimés à la fusion.
- `LIVRAISON.md` : rapport de fin de jalon, écrit pour Lucas.

## Façon de travailler

- Un seul jalon par session. Lire `PITCH.md`, `CONTRATS.md` et le jalon courant avant tout plan.
- Écrire le plan dans `plans/` et attendre la validation de Lucas avant de coder.
- Ne prendre qu'une exigence à la fois dans `FEUILLE_DE_ROUTE.json`.
- Ne jamais supprimer ni désactiver un test pour le faire passer.

## Garde-fous

- Toujours : lancer les tests avant de déclarer une exigence terminée ; mettre à jour `CONTRATS.md` si une entrée ou une sortie change.
- Demander d'abord : nouvelle dépendance, nouveau module ou sous-système absent de `PITCH.md` et de la feuille de route, changement d'une règle qui figure dans `DECISIONS/`, toute suppression de fichier ou de données.
- Jamais : modifier le hors-périmètre de `PITCH.md`, fusionner ou pousser sur `main` sans validation de Lucas.

## Journal de décisions

À la fin d'un plan ou d'un jalon, repérer les décisions durables (règle métier, choix d'architecture, exclusion de périmètre). Pour chacune : la justifier en une phrase, demander confirmation à Lucas, puis seulement écrire `DECISIONS/NNNN-titre.md` d'après `DECISIONS/0000-modele.md` et mettre à jour l'index. Une proposition sans réponse reste ouverte : ne pas la considérer comme refusée.

## Fin de jalon

Écrire `LIVRAISON.md` d'après le modèle, lister les fichiers modifiés hors de ceux annoncés dans le plan, et s'arrêter. Lucas valide avant toute fusion.
