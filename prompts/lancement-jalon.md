# Prompt : lancer un jalon (agent de code)

À coller dans une session neuve de l'agent de code. Le prompt reste court : le contexte est dans les fichiers du projet. Si tu as envie d'y ajouter des explications, ajoute-les plutôt à `PITCH.md`, `CONTRATS.md` ou `AGENTS.md`.

## Prompt

```
Jalon à réaliser : [J2]

1. Lis AGENTS.md, PITCH.md, CONTRATS.md et le jalon [J2] de FEUILLE_DE_ROUTE.json.
2. Écris un plan dans plans/PLAN-[J2].md d'après plans/PLAN-modele.md.
3. Arrête-toi et attends ma validation avant d'écrire du code.

Après validation : traite une exigence à la fois, dans l'ordre. Lance la vérification de chaque exigence avant de passer passes à true.
Termine avec la skill livrer-jalon (ou, à défaut, remplis LIVRAISON.md d'après son modèle), puis arrête-toi. Ne fusionne pas.
```

## Avant de lancer

- Le jalon précédent est fusionné ou abandonné, et la branche de travail est à jour.
- Les `[À TRANCHER]` de `PITCH.md` concernés par ce jalon sont résolus.
- Les tests actuels passent (sinon, c'est le premier sujet).

## À la validation du plan

Vérifier : les exigences visées sont celles du jalon, les fichiers prévus correspondent aux fiches concernées, rien du hors-périmètre n'apparaît, aucun nouveau module n'est introduit sans raison. Répondre au plan par « validé » ou par la liste des corrections.
