# Prompt : corriger ou reprendre un jalon

Pour une session neuve, quand la livraison ne convient pas ou que la session précédente s'est arrêtée en cours de route.

## Prompt

```
Reprise du jalon [J2].

1. Lis AGENTS.md, CONTRATS.md, plans/PLAN-[J2].md, LIVRAISON.md s'il existe, et l'état de FEUILLE_DE_ROUTE.json.
2. Résume en 5 lignes maximum : ce qui est fait (exigences à true), ce qui reste, et ce qui ne va pas selon le problème ci-dessous.
3. Propose une correction limitée au problème et attends ma validation.

Problème constaté : [décrire ce que tu as observé, avec l'exemple réel d'entrée et la sortie obtenue]

Contrainte : ne touche à aucun fichier hors de ceux déjà listés dans le plan, sauf accord explicite.
```

## Si le même problème revient

Ne pas le corriger une troisième fois dans le prompt. Choisir une des options :

- le transformer en test (exemple réel dans `CONTRATS.md` et vérification dans la feuille de route) ;
- l'ajouter comme ligne de `AGENTS.md` (skill `rediger-agents-md`) ;
- si c'est une règle métier, en faire une décision dans `DECISIONS/`.
