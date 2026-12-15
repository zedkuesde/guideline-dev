# guideline-dev

Noyau de documents et skills pour cadrer et piloter un projet développé avec un agent de code. Né du constat suivant : les cahiers des charges deviennent illisibles, les mêmes règles sont réécrites partout, et l'agent construit des systèmes que personne n'avait demandés. Le rapport d'origine est dans `docs/POURQUOI.md`.

## Contenu

- `template/` : les documents à copier à la racine d'un nouveau projet.
- `skills/` : deux skills au format Codex (`SKILL.md`), à copier dans `.agents/skills/` du projet, ou à coller comme prompt dans n'importe quel assistant.
- `docs/POURQUOI.md` : justification des choix et sources.

## Les six fichiers du noyau

| Fichier | Rôle | Qui écrit | Qui décide |
|---|---|---|---|
| `AGENTS.md` | Commandes, tests, garde-fous, règles de travail | Lucas, ou l'IA propose et Lucas relit ligne à ligne | Lucas |
| `PITCH.md` | Problème, MVP, hors-périmètre | L'IA rédige depuis la discussion | Lucas (appétit, MVP, hors-périmètre, base de comparaison) |
| `CONTRATS.md` | Entrées, sorties, règles citées, exemple réel par fonction | L'IA rédige, Lucas fournit les exemples réels | Lucas valide |
| `DECISIONS/` | Journal des décisions durables (une règle, un endroit) | L'IA propose, puis écrit après accord | Lucas confirme chaque entrée |
| `FEUILLE_DE_ROUTE.json` | Exigences par jalon, toutes à `false` au départ | L'IA rédige | Lucas valide le contenu ; l'agent ne coche que `passes` |
| `LIVRAISON.md` | Rapport d'une page en fin de jalon | L'agent de code | Lucas relit avant fusion |

Un septième élément est jetable : `plans/PLAN-*.md`, écrit avant chaque jalon, relu par Lucas, supprimé à la fusion.

## Démarrer un projet

1. Copier le contenu de `template/` à la racine du projet, et `skills/` dans `.agents/skills/`.
2. Lancer la skill `cadrer-projet` (ou coller son contenu dans l'assistant) : il interroge Lucas et remplit `PITCH.md`, `CONTRATS.md`, `FEUILLE_DE_ROUTE.json`.
3. Relire `PITCH.md` et `AGENTS.md` en entier. Résoudre tous les `[À TRANCHER]`.
4. Un jalon par session : l'agent lit le noyau, écrit un plan dans `plans/`, Lucas le valide, l'agent code une exigence à la fois.
5. En fin de jalon, skill `livrer-jalon` : `LIVRAISON.md`, décisions proposées, porte de compréhension. Lucas valide avant fusion.

## Compatibilité

- Les fichiers sont du Markdown et du JSON sans règle propre à un modèle. Le même noyau sert avec Codex, Claude ou un autre assistant.
- Codex lit `AGENTS.md` nativement. Claude Code lit `AGENTS.md` en l'absence de `CLAUDE.md` ; sinon un `CLAUDE.md` d'une ligne `@AGENTS.md` suffit.
- Garder `AGENTS.md` court : Codex plafonne par défaut la taille cumulée des fichiers d'instructions.

## Outils existants

- Shape Up : méthode (livre gratuit). Seule la forme du pitch est reprise, dans `PITCH.md`.
- OpenSpec : outil installable (CLI et skills) qui gère des specs et des changements. Il recouvre en partie `CONTRATS.md`, les plans et la feuille de route. À essayer plus tard sur un projet existant, pas en parallèle du noyau.
- ADR : format des entrées de `DECISIONS/`.
