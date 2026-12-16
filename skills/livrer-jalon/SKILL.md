---
name: livrer-jalon
description: Clore un jalon en vérifiant les exigences, le périmètre et le diff, en écrivant LIVRAISON.md et en proposant les décisions durables à confirmer. À utiliser quand l'implémentation d'un jalon est terminée, avant toute fusion. Ne pas utiliser pour démarrer un jalon.
---

# Livrer un jalon

Objectif : permettre à Lucas de constater le résultat sur un exemple réel en quelques minutes, sans lire le diff.

## Déroulé

1. Relancer la vérification en console de chaque exigence visée par le plan. Ne passer `passes` à `true` que sur un résultat constaté dans cette session, et coller la fin de la sortie réelle dans `LIVRAISON.md`. Les exigences à vérification manuelle (interface, clic, Finder) ne sont pas lancées : elles gardent `passes=false` et vont dans la section « À constater par Lucas » avec les étapes exactes et le résultat attendu. Ne pas piloter le navigateur ni analyser de captures d'écran.
2. Lancer `python3 scripts/verifier_perimetre.py plans/PLAN-Jx.md` et reporter son résultat. Un fichier hors plan est expliqué ou annulé.
3. Lancer le sous-agent `reviewer` sur le diff du jalon et reporter ses trois listes telles quelles, sans les reformuler.
4. Vérifier que les fiches de `CONTRATS.md` concernées sont à jour (entrées, sorties, exemple).
5. Repérer les décisions durables, les proposer à Lucas avec une phrase de justification chacune, et attendre sa réponse avant d'écrire dans `DECISIONS/`.
6. Écrire `LIVRAISON.md` d'après le modèle, en termes d'entrées et de sorties, avec la section « Comment le constater » (commande, exemple réel, résultat attendu).
7. Mettre à jour `avancement.md` (statut du jalon, branche, PR, prochaine action ; 60 lignes maximum, l'historique va dans `DECISIONS/`). Tant qu'une exigence manuelle n'est pas constatée par Lucas, le jalon n'est pas terminé : l'écrire.
8. Répondre aux trois questions de la porte de compréhension, en une phrase chacune.
9. S'arrêter. Ne pas fusionner, ne pas pousser sur `main`. Proposer la suppression du plan jetable à la fusion et attendre l'accord de Lucas.

Si un blocage a eu lieu pendant le jalon (règles d'arrêt de `AGENTS.md`), le consigner dans « Arrêts et blocages » : ne pas le présenter comme un jalon terminé.
