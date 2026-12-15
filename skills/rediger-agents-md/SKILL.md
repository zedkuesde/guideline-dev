---
name: rediger-agents-md
description: Rédiger ou mettre à jour le AGENTS.md d'un projet en interrogeant Lucas, à partir de template/AGENTS.md. À utiliser au démarrage d'un projet, ou quand l'agent de code répète une erreur. Ne pas utiliser pour documenter le projet : le contexte du projet va dans PITCH.md et CONTRATS.md.
---

# Rédiger AGENTS.md

Principe : `AGENTS.md` ne contient que ce que l'agent de code ne peut pas déduire en lisant le dépôt. Lucas relit chaque ligne. Rester sous 60 lignes.

## Déroulé

1. Partir de `template/AGENTS.md`. Garder tel quel les blocs « Façon de travailler », « Garde-fous », « Journal de décisions » et « Fin de jalon » sauf demande contraire de Lucas.
2. Poser les questions suivantes, une à la fois, en proposant une réponse par défaut quand le dépôt existe déjà (lire `package.json`, `pyproject.toml`, `Makefile`, la CI) :
   - Quelle commande installe le projet ? lance les tests ? lance le lint ou les types ? lance le projet en local ?
   - Quelle est la stack, avec les versions qui comptent ?
   - Qu'est-ce que l'agent ne doit jamais toucher (fichiers générés, secrets, dossiers de données, production) ?
   - Qu'est-ce qui demande ton accord avant d'agir (dépendances, migrations, suppressions) ?
   - Quelles erreurs l'agent a-t-il déjà faites plus d'une fois ?
3. Pour chaque ligne proposée, indiquer sa provenance : `Lucas`, `lu dans le dépôt` ou `déduit`. Les lignes `déduit` sont soumises à validation avant écriture.
4. Ne pas ajouter : description du projet, liste de fichiers, conventions que le linter applique déjà, rappels généraux de bonne pratique.
5. Pour chaque ligne ajoutée à cause d'une erreur répétée, noter dans un commentaire `<!-- ajouté : date, erreur observée -->`. Quand l'erreur disparaît ou que la règle est devenue un test, proposer de retirer la ligne.
6. Terminer en affichant le fichier complet et le nombre de lignes, puis demander la validation de Lucas.
