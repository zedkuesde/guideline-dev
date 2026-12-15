# guideline-dev

Noyau de documents, skills, sous-agents et garde-fous pour cadrer et piloter un projet développé avec un agent de code. Né du constat suivant : les cahiers des charges deviennent illisibles, les mêmes règles sont réécrites partout, et l'agent construit des systèmes que personne n'avait demandés. Justification et sources : `docs/POURQUOI.md`.

## Contenu

- `template/` : ce qui est copié dans un nouveau projet : les six fichiers du noyau, `plans/`, `scripts/verifier_perimetre.py` et `.codex/agents/` (sous-agents).
- `skills/` : quatre skills au format Codex (`SKILL.md`), copiées dans `.agents/skills/` du projet, ou collées comme prompt dans n'importe quel assistant.
- `prompts/` : prompts courts pour lancer ou reprendre un jalon.
- `bootstrap.sh` : installe tout dans un projet sans rien écraser.
- `docs/POURQUOI.md` : choix et sources.

## Installer dans un projet

```
git clone https://github.com/zedkuesde/guideline-dev /tmp/guideline-dev
/tmp/guideline-dev/bootstrap.sh /chemin/du/projet
```

Les fichiers déjà présents sont ignorés et listés. Un script ne consomme aucun jeton. Si tu préfères passer par Codex, prompt équivalent : « Clone zedkuesde/guideline-dev dans /tmp, lance bootstrap.sh vers ce dossier, résume ce qui a été copié ou ignoré, ne modifie rien d'autre. »

## Les six fichiers du noyau

| Fichier | Rôle | Qui écrit | Qui décide |
|---|---|---|---|
| `AGENTS.md` | Commandes, tests, garde-fous, règles d'arrêt, règles de travail | L'agent A propose (skill `rediger-agents-md`), Lucas relit ligne à ligne | Lucas |
| `PITCH.md` | Problème, MVP, hors-périmètre | L'agent A rédige depuis la discussion | Lucas (appétit, MVP, hors-périmètre, base de comparaison) |
| `CONTRATS.md` | Entrées, sorties, règles citées, exemple réel par fonction | L'agent A rédige, Lucas fournit les exemples réels | Lucas valide |
| `DECISIONS/` | Journal des décisions durables (une règle, un endroit) | L'agent propose, puis écrit après accord | Lucas confirme chaque entrée |
| `FEUILLE_DE_ROUTE.json` | Jalons, fiches touchées, exigences, toutes à `false` au départ | L'agent A rédige (skill `decouper-jalons`) | Lucas valide ; l'agent B ne coche que `passes` |
| `LIVRAISON.md` | Rapport d'une page en fin de jalon | L'agent B | Lucas constate le résultat |

Plus un document jetable : `plans/PLAN-*.md`, écrit avant chaque jalon, supprimé à la fusion.

## Qui fait quoi

| Étape | Outil | Résultat |
|---|---|---|
| Cadrage, découpage, `AGENTS.md` (une fois par projet) | Agent A, avec les skills | Fichiers du noyau dans le dépôt |
| Lancement d'un jalon | Lucas, prompt court dans une session neuve de l'agent B | Session de l'agent B |
| Plan | Agent B, puis `plan_checker` | `plans/PLAN-Jx.md` avec résumé et avis |
| Validation du plan | Lucas (contrôle de portée, voir ci-dessous), éventuellement avec l'agent A | « validé » ou corrections |
| Réalisation | Agent B, règles d'arrêt actives | Code, tests, commits sur une branche |
| Vérification | Tests et `scripts/verifier_perimetre.py` (déterministes), puis `reviewer` | Sorties réelles et écarts |
| Livraison | Agent B (skill `livrer-jalon`) | `LIVRAISON.md` |
| Constat | Lucas, sur l'exemple réel | Fusion ou prompt de reprise |

## Ce que Lucas valide, et ce qu'il ne valide pas

Lucas n'a pas à juger la conception technique d'un plan. Ce qu'il est le seul à pouvoir faire :
1. Décider le pitch : problème, MVP, hors-périmètre, base de comparaison.
2. Fournir les exemples réels et dire ce qu'est une bonne sortie.
3. Contrôler la portée du plan, sans compétence technique : les fonctions du tableau sont celles attendues pour le jalon, `plan_checker` n'a aucun « non » ni « à vérifier » sans réponse, aucun grand élément nouveau n'apparaît.
4. Constater le résultat en lançant la commande de « Comment le constater » sur l'exemple réel.

La relecture technique est confiée à des contrôles déterministes (tests, script de périmètre) et à des relecteurs IA en session neuve. Ces relecteurs réduisent le risque sans le supprimer : ils restent un filtre. Brancher l'agent A (autre modèle) comme relecteur automatique est possible plus tard ; le constat sur exemple réel reste humain, parce qu'un agent qui juge son propre travail se déclare souvent satisfait à tort.

## Règles d'arrêt (boucles test-échec)

Elles sont dans `template/AGENTS.md`, avec des seuils de départ : diagnostic avant correction, arrêt après 2 corrections différentes du même échec ou 3 modifications consécutives sans changement, arrêt après 8 cycles par exigence, aucun test modifié pour passer, tests en mode court. Complément à faire du côté de l'outil : travailler sur une branche avec un commit propre au départ, pour pouvoir tout annuler. Les limites de tours ou de budget propres à Codex n'ont pas été vérifiées.

## Compatibilité

- Les fichiers sont du Markdown, du JSON et du TOML sans règle propre à un modèle, sauf les sous-agents (noms de modèles Codex dans `.codex/agents/`, à adapter).
- Codex lit `AGENTS.md` nativement. Claude Code lit `AGENTS.md` en l'absence de `CLAUDE.md` ; sinon un `CLAUDE.md` d'une ligne `@AGENTS.md` suffit.
- Garder `AGENTS.md` court : Codex plafonne par défaut la taille cumulée des fichiers d'instructions.

## Outils existants

- Shape Up : méthode (livre gratuit). Seule la forme du pitch est reprise, dans `PITCH.md`.
- OpenSpec : outil installable (CLI et skills) qui gère des specs et des changements. Il recouvre en partie `CONTRATS.md`, les plans et la feuille de route. À essayer plus tard sur un projet existant, pas en parallèle du noyau.
- ADR : format des entrées de `DECISIONS/`.
