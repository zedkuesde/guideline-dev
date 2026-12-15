# Prompt : lancer un jalon (agent de code)

À coller dans une session neuve de l'agent de code. Le prompt reste court : le contexte est dans les fichiers du projet. Si tu as envie d'y ajouter des explications, ajoute-les plutôt à `PITCH.md`, `CONTRATS.md` ou `AGENTS.md`.

## Prompt

```
Jalon à réaliser : [J2]

1. Lis AGENTS.md, PITCH.md, CONTRATS.md et le jalon [J2] de FEUILLE_DE_ROUTE.json.
2. Écris un plan dans plans/PLAN-[J2].md d'après plans/PLAN-modele.md.
3. Fais vérifier le plan par le sous-agent plan_checker et colle son avis dans le plan.
4. Arrête-toi et attends ma validation avant d'écrire du code.

Après validation : traite les exigences du jalon une par une, dans l'ordre, et enchaîne sans t'arrêter entre deux. Ne t'arrête qu'à une règle d'arrêt d'AGENTS.md, ou une fois toutes les exigences vérifiées (alors livrer-jalon).
Termine avec la skill livrer-jalon (ou, à défaut, suis son déroulé et le modèle LIVRAISON.md), puis arrête-toi. Ne fusionne pas.
```

## Avant de lancer

- Le jalon précédent est fusionné ou abandonné, et la branche de travail est à jour.
- Les `[À TRANCHER]` de `PITCH.md` concernés par ce jalon sont résolus.
- Les tests actuels passent (sinon, c'est le premier sujet).

## À la validation du plan

Lire le « Résumé pour Lucas » et l'avis de `plan_checker`. Vérifier sans compétence technique :
- les fonctions du tableau sont celles que tu attends pour ce jalon ;
- l'avis de `plan_checker` ne contient ni « non » ni « à vérifier » sans réponse ;
- le plan ne contient pas de grand élément nouveau que tu n'as jamais demandé.

En cas de doute, soumets le plan et l'avis à l'agent A en demandant : « ce plan répond-il au jalon, et que dois-je trancher moi-même ? ». Réponds au plan par « validé » ou par la liste des corrections.
