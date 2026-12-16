# guideline-dev

Noyau de documents, skills, sous-agents et garde-fous pour cadrer et piloter un projet développé avec un agent de code. Né du constat suivant : les cahiers des charges deviennent illisibles, les mêmes règles sont réécrites partout, et l'agent construit des systèmes que personne n'avait demandés. Justification et sources : `docs/POURQUOI.md`.

## Contenu

- `template/` : ce qui est copié dans un nouveau projet : les six fichiers du noyau, `plans/`, `scripts/` (`verifier_perimetre.py`, `revue_externe.py`), `.env.example` et `.codex/agents/` (sous-agents).
- `skills/` : quatre skills au format Codex (`SKILL.md`), copiées dans `.agents/skills/` du projet, ou collées comme prompt dans n'importe quel assistant.
- `prompts/` : prompts courts pour lancer ou reprendre un jalon, et `checklist-revue.md` (les cinq étapes de revue d'un jalon). Copiés dans `prompts/` du projet.
- `bootstrap.sh` : installe tout dans un projet sans rien écraser.
- `docs/POURQUOI.md` : choix et sources.

## Installer dans un projet

```
git clone https://github.com/zedkuesde/guideline-dev /tmp/guideline-dev
sh /tmp/guideline-dev/bootstrap.sh /chemin/du/projet
```

Les fichiers déjà présents sont ignorés et listés. Un script ne consomme aucun jeton. Le script crée aussi `.env` depuis `.env.example` (droits 600) et ajoute `.env` au `.gitignore` du projet. Si tu préfères passer par Codex, prompt équivalent : « Clone zedkuesde/guideline-dev dans /tmp, lance `sh bootstrap.sh` vers ce dossier, résume ce qui a été copié ou ignoré, ne modifie rien d'autre. »

Après l'installation :

1. Renseigner `OPENROUTER_API_KEY` dans `.env` du projet (voir la section Revue externe).
2. Relire `AGENTS.md` et résoudre les `[À TRANCHER]`.
3. Ouvrir le projet dans Codex et l'approuver : les sous-agents et la configuration de `.codex/` ne sont chargés que dans un projet de confiance.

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
| Revue du cadrage (facultative) | `scripts/revue_externe.py cadrage` | Avis d'un modèle d'une autre famille |
| Lancement d'un jalon | Lucas, prompt court dans une session neuve de l'agent B | Session de l'agent B |
| Plan | Agent B, puis `plan_checker` et l'avis externe | `plans/PLAN-Jx.md` avec résumé et avis |
| Validation du plan | Lucas (contrôle de portée, voir ci-dessous), éventuellement avec l'agent A | « validé » ou corrections |
| Réalisation | Agent B, règles d'arrêt actives | Code, tests, commits sur une branche |
| Vérification | Tests et `scripts/verifier_perimetre.py` (déterministes), puis `reviewer` et l'avis externe | Sorties réelles et écarts |
| Livraison | Agent B (skill `livrer-jalon`) | `LIVRAISON.md` |
| Constat | Lucas, sur l'exemple réel, avec `prompts/checklist-revue.md` ; il note ses réponses et ses mesures dans la section « Revue de Lucas » de `LIVRAISON.md` | Fusion ou prompt de reprise |

## Ce que Lucas valide, et ce qu'il ne valide pas

Lucas n'a pas à juger la conception technique d'un plan. Ce qu'il est le seul à pouvoir faire :
1. Décider le pitch : problème, MVP, hors-périmètre, base de comparaison.
2. Fournir les exemples réels et dire ce qu'est une bonne sortie.
3. Contrôler la portée du plan, sans compétence technique : les fonctions du tableau sont celles attendues pour le jalon, `plan_checker` n'a aucun « non » ni « à vérifier » sans réponse, l'avis externe n'a aucun point BLOQUANT sans réponse, aucun grand élément nouveau n'apparaît.
4. Constater le résultat en lançant la commande de « Comment le constater » sur l'exemple réel.

La relecture technique est confiée à des contrôles déterministes (tests, script de périmètre), à des relecteurs IA en session neuve et à un avis externe d'une autre famille de modèle. Ces relecteurs réduisent le risque sans le supprimer : ils restent un filtre. Le constat sur exemple réel reste humain, parce qu'un agent qui juge son propre travail se déclare souvent satisfait à tort.

## Revue externe (autre famille de modèle)

`scripts/revue_externe.py` envoie des fichiers du projet à un modèle OpenRouter et affiche son avis. Il ne modifie rien. Trois modes :

```
python3 scripts/revue_externe.py cadrage
python3 scripts/revue_externe.py plan plans/PLAN-J1.md
python3 scripts/revue_externe.py diff plans/PLAN-J1.md [branche_de_base]
```

- Fichiers envoyés : `PITCH.md`, `CONTRATS.md`, l'index et les fichiers de `DECISIONS/` (hors modèle 0000), puis la feuille de route (cadrage, plan) ou le plan et le diff git (diff).
- Configuration : `.env` à la racine du projet (`OPENROUTER_API_KEY`, `REVIEW_MODEL`). Choisir un modèle d'une autre famille que l'agent de code, et copier son identifiant exact depuis openrouter.ai/models.
- Bibliothèque standard seulement : pas de `pip`, donc pas de venv. Python 3.9 ou plus.
- La sortie est plafonnée à 8000 tokens par défaut (réglable avec `REVIEW_MAX_TOKENS` dans `.env`), avec un effort de réflexion faible (`REVIEW_REASONING`, mettre `off` pour ne pas l'envoyer). Les tokens de réflexion comptent dans la limite : un plafond trop bas peut couper la réponse, ce que le script signale. Les tokens et le coût sont affichés sur la sortie d'erreur.
- Les fichiers lus sont envoyés à OpenRouter et au fournisseur du modèle : ne pas y mettre de secret ni de données personnelles. Fixer une limite de crédit sur la clé.
- Si l'agent n'a pas le droit d'accéder au réseau, Lucas lance la commande lui-même et colle le résultat dans le plan.
- C'est une hypothèse de travail : l'intérêt d'un relecteur d'une autre famille n'est pas mesuré ici (voir `docs/POURQUOI.md`).

## Sous-agents : où ils vivent

Les sous-agents sont dans `.codex/agents/` du projet : le projet est autonome. Un sous-agent du projet prime sur un sous-agent global de même nom dans `~/.codex/agents/`. Codex ne charge `.codex/` que dans un projet de confiance. Les noms de modèles des fichiers `.toml` sont à adapter à ton compte et à ton budget. Un sous-agent hérite du fournisseur et des permissions de la session qui le lance : il ne peut pas utiliser un autre fournisseur (par exemple OpenRouter) que celui de la session.

## Règles d'arrêt (boucles test-échec)

Elles sont dans `template/AGENTS.md`, avec des seuils de départ : diagnostic avant correction, arrêt après 2 corrections différentes du même échec ou 3 modifications consécutives sans changement, arrêt après 8 cycles par exigence, aucun test modifié pour passer, tests en mode court. Complément à faire du côté de l'outil : travailler sur une branche avec un commit propre au départ, pour pouvoir tout annuler. Les limites de tours ou de budget propres à Codex n'ont pas été vérifiées.

## Compatibilité

- Les fichiers sont du Markdown, du JSON et du TOML sans règle propre à un modèle, sauf les sous-agents (noms de modèles Codex dans `.codex/agents/`, à adapter).
- Codex lit `AGENTS.md` nativement. Claude Code lit `AGENTS.md` en l'absence de `CLAUDE.md` ; sinon un `CLAUDE.md` d'une ligne `@AGENTS.md` suffit.
- Garder `AGENTS.md` court : Codex plafonne par défaut la taille cumulée des fichiers d'instructions.
- Les scripts nécessitent `python3` (3.9 ou plus) et `git`.

## Outils existants

- Shape Up : méthode (livre gratuit). Seule la forme du pitch est reprise, dans `PITCH.md`.
- OpenSpec : outil installable (CLI et skills) qui gère des specs et des changements. Il recouvre en partie `CONTRATS.md`, les plans et la feuille de route. À essayer plus tard sur un projet existant, pas en parallèle du noyau.
- ADR : format des entrées de `DECISIONS/`.
