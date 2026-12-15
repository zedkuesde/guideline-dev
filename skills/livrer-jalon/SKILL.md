---
name: livrer-jalon
description: Clore un jalon en vérifiant les exigences, en écrivant LIVRAISON.md et en proposant les décisions durables à confirmer. À utiliser quand l'implémentation d'un jalon est terminée, avant toute fusion. Ne pas utiliser pour démarrer un jalon.
---

# Livrer un jalon

Objectif : permettre à Lucas de comprendre ce qui a changé en quelques minutes, sans lire le diff.

## Déroulé

1. Relancer la vérification de chaque exigence visée par le plan. Ne passer `passes` à `true` que sur un résultat constaté dans cette session.
2. Comparer les fichiers réellement modifiés à ceux annoncés dans `plans/`. Lister l'écart dans la section « Hors plan » de `LIVRAISON.md`.
3. Vérifier que les fiches de `CONTRATS.md` concernées sont à jour (entrées, sorties, exemple).
4. Repérer les décisions durables, les proposer à Lucas avec une phrase de justification chacune, et attendre sa réponse avant d'écrire dans `DECISIONS/`.
5. Écrire `LIVRAISON.md` d'après le modèle, en termes d'entrées et de sorties.
6. Répondre aux trois questions de la porte de compréhension, en une phrase chacune.
7. S'arrêter. Ne pas fusionner, ne pas pousser sur `main`. Proposer la suppression du plan jetable à la fusion et attendre l'accord de Lucas.
