---
name: cadrer-projet
description: Cadrer un nouveau projet ou une grosse fonctionnalité avant tout code, en interrogeant Lucas pour remplir PITCH.md, CONTRATS.md, FEUILLE_DE_ROUTE.json et DECISIONS/. À utiliser au démarrage d'un projet ou d'un jalon majeur. Ne pas utiliser pour corriger un bug ou implémenter un jalon déjà cadré.
---

# Cadrer un projet

Objectif : produire un noyau court que Lucas relit vraiment. Lucas décide, l'IA rédige.

## Règles de rédaction

- Ne jamais inventer une décision. Toute information absente reste marquée `[À TRANCHER]` et fait l'objet d'une question.
- Ce que l'IA déduit est marqué `[DÉDUIT, À VALIDER]`.
- Une question à la fois, dans l'ordre ci-dessous. Reformuler la réponse en une ligne avant de passer à la suite.
- Poser chaque question en texte simple dans le chat (pas de carte ni de formulaire), avec deux ou trois exemples de réponses possibles. Lucas n'est pas technique : pas de jargon sans explication en une phrase. Une réponse « je ne sais pas » est acceptable : la noter `[À TRANCHER]` plutôt que de la combler.
- Toute donnée dont l'outil dépendra (liste d'étapes, modèle de fichier, format, jeu d'essai) doit exister dans le dépôt ou être marquée `[À TRANCHER]` avec une question à Lucas. Ne jamais écrire « fournie par Lucas » sans la lui avoir demandée.
- Rester court : `PITCH.md` tient sur une page, une fiche de `CONTRATS.md` sur un écran.
- Une règle métier est écrite une seule fois, dans `DECISIONS/`. Ailleurs, on cite son identifiant.
- Ne rien écrire dans `AGENTS.md` que l'agent puisse déduire du code. Proposer des lignes, Lucas les valide.

## Déroulé

1. Problème : demander une situation concrète vécue, pas une fonctionnalité.
2. Base de comparaison : « sans l'outil, que fais-tu ? ». Si la réponse est « presque rien » ou « très vite », signaler que la valeur de l'outil est à justifier.
3. Appétit : temps maximum. Rappeler qu'on coupe le périmètre plutôt que de rallonger.
4. MVP : 3 à 5 comportements. Pour chaque candidat, demander « sans cela, le MVP fonctionne-t-il ? ». Si oui, le déplacer en hors-périmètre.
5. Hors-périmètre : chaque élément reçoit une destination (`fait par moi`, `outil séparé`, `plus tard`). Proposer en particulier ce qui est mieux fait à la main ou par un outil existant.
6. Interface (seulement si le projet en a une) : demander où l'outil est utilisé (ordinateur, iPhone, les deux) et si Lucas a une référence visuelle (une application ou une capture). Sans référence, ce qui est fréquent, poser trois questions de goût avec deux ou trois exemples chacune : l'ambiance, la couleur dominante, un rendu dense ou aéré. Remplir la section « Interface » de `PITCH.md` et proposer un `DESIGN.md` d'après `template/DESIGN.md`, valeurs marquées `[DÉDUIT, À VALIDER]`. Si l'outil doit s'ouvrir sur un téléphone, le noter : le serveur local devra écouter sur le réseau.
7. Contrats : pour chaque fonction ou module du MVP, demander entrées, sorties et un exemple réel. Refuser une fiche sans exemple réel. Demander aussi quelles données ou fichiers existants la fonction utilise, et où ils se trouvent.
8. Décisions : pour chaque règle citée (seuil, format, priorité), proposer une entrée `DECISIONS/` et demander confirmation avant de l'écrire. Pour une décision qui touche un fichier du projet, préciser qui l'écrit : l'outil développé, ou l'agent en session de développement.
9. Pièges et cas d'erreur : chacun doit correspondre à une exigence ou à un test de la feuille de route. Sinon, ajouter l'exigence ou retirer le piège.
10. Feuille de route : découper en jalons observables. Pour chaque exigence, chercher d'abord une vérification automatique (test, commande, script) que l'agent lance seul. Ne garder un scénario manuel que pour ce que seul Lucas peut juger (apparence, ressenti, usage réel), avec une phrase de justification. Proposer cette répartition à Lucas et attendre sa validation. Tout est `passes: false`.

## Fin

- Remplir `PITCH.md`, `CONTRATS.md` (avec la carte), `FEUILLE_DE_ROUTE.json`, `DECISIONS/` d'après le dossier `template/`, et `DESIGN.md` si le projet a une interface (le supprimer sinon).
- Vérifier, en l'écrivant : un tableau règle → identifiant de décision, où aucune règle n'apparaît deux fois (deux décisions sur le même sujet sont fusionnées) ; aucun élément du MVP sans fiche ; aucun `[À TRANCHER]` oublié ; aucune donnée externe manquante ; chaque piège relié à une exigence ; chaque exigence avec sa vérification, automatique par défaut.
- Terminer par la liste de ce que Lucas doit relire, avec une estimation de longueur de lecture.
- Ne pas commencer à coder.
