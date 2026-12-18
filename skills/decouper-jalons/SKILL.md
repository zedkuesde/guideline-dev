---
name: decouper-jalons
description: Découper un MVP déjà cadré en jalons exécutables par un agent de code et remplir FEUILLE_DE_ROUTE.json. À utiliser après cadrer-projet, ou pour redécouper un jalon trop gros. Ne pas utiliser pour écrire le plan technique d'un jalon : c'est le travail de l'agent de code, dans plans/.
---

# Découper en jalons

Entrées : `PITCH.md` (MVP, hors-périmètre) et `CONTRATS.md` (fiches). Sortie : `FEUILLE_DE_ROUTE.json`. Ces règles sont des heuristiques de travail, à ajuster après les premiers jalons réels.

## Règles de découpage

1. Chaque jalon produit un résultat que Lucas peut constater lui-même (une commande lancée, un fichier produit, un écran). Un jalon « mise en place technique » sans résultat observable est interdit, sauf J0 (voir ci-dessous).
2. J0 : commandes d'installation, de test et de lancement qui fonctionnent, un test vide qui passe. Il permet de renseigner les commandes de `AGENTS.md`.
3. J1 : la tranche la plus fine qui traverse tout le MVP de bout en bout, avec des données réelles et sans soigner les cas limites. Elle sert à vérifier tôt que l'outil apporte de la valeur par rapport à « sans l'outil, je fais » (`PITCH.md`).
4. Les jalons suivants ajoutent une capacité ou traitent des cas limites, dans l'ordre de leur valeur pour le MVP.
5. Taille : de 3 à 7 exigences par jalon, réalisables en une session de l'agent. Au-delà, redécouper.
6. Chaque exigence décrit un comportement, pas une tâche. Elle a une vérification exacte et renvoie à une fiche de `CONTRATS.md`. Marquer chaque vérification « automatique » (commande lançable en console par l'agent) ou « manuelle » (interface, clic, choix de dossier : scénario exact en étapes, constaté par Lucas, jamais lancé par l'agent). Quand c'est possible, préférer une vérification automatique.
7. Une fiche de `CONTRATS.md` doit être couverte par au moins une exigence. Une exigence sans fiche signale soit une fiche manquante, soit un élément hors-périmètre.
8. Deux jalons qui touchent les mêmes fichiers ne se lancent pas en parallèle. Pour deux jalons en parallèle, vérifier que leurs fiches de contrats sont disjointes.
9. Rien de ce qui figure dans le hors-périmètre de `PITCH.md` n'apparaît dans une exigence.
10. Chaque jalon liste ses fiches dans le champ `contrats` de `FEUILLE_DE_ROUTE.json`. C'est ce qui permet de savoir, avant de lancer, quelles fonctions il touche.
11. Si le projet a une interface : le premier jalon fonctionnel reste sans mise en forme soignée (règle 3). Prévoir ensuite un jalon visuel dédié, qui applique `DESIGN.md` écran par écran, avant d'ajouter de nouvelles capacités. Ses exigences d'apparence sont des vérifications manuelles (Lucas regarde et envoie des captures de ce qui ne va pas). Les parties vérifiables en console (feuille de style chargée, éléments présents) restent automatiques.

## Déroulé

1. Lister les fiches du MVP et leurs dépendances d'après la carte de `CONTRATS.md`.
2. Proposer J0, puis J1, puis les suivants. Présenter à Lucas, pour chaque jalon, une vue en deux parties :
   - un tableau des fonctions touchées (fiche, nom, entrées, sorties, nouvelle ou modifiée), construit à partir de `CONTRATS.md` sans le recopier dans un fichier ;
   - la carte de `CONTRATS.md` avec les fiches du jalon mises en évidence, et le résultat que Lucas pourra constater lui-même.
3. Pour chaque exigence, écrire la vérification et la marquer automatique ou manuelle. Si elle ne peut pas être exécutée, la reformuler ou la signaler à Lucas.
4. Après accord de Lucas, remplir `FEUILLE_DE_ROUTE.json` avec `passes: false` partout.
5. Signaler à Lucas les points suivants : jalons de plus de 7 exigences, fiches non couvertes, exigences sans vérification, exigences uniquement manuelles.
