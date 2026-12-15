# Pourquoi ce noyau

Choix et sources. Le rapport complet (« Méthode de développement assisté et protocole d'évaluation ») a été partagé dans la conversation et peut être ajouté ici après validation.

| Choix | Raison | Source |
|---|---|---|
| `AGENTS.md` court, sans contenu déductible du code | Les fichiers de contexte générés par LLM n'aident pas et augmentent le coût d'environ 20 % | [Étude ICLR sur AGENTS.md](https://arxiv.org/pdf/2602.11988) |
| Six zones d'une bonne spec : commandes, tests, structure, style, Git, garde-fous | Cadre repris pour décider ce qui va dans `AGENTS.md` | [Addy Osmani, bonnes specs](https://addyosmani.com/blog/good-spec/) |
| `PITCH.md` : problème, appétit, solution, pièges, hors-périmètre | Format du pitch de Shape Up | [Shape Up, chapitre 6](https://basecamp.com/shapeup/1.5-chapter-06) |
| Journal de décisions avec confirmation humaine | Les ADR donnent à l'agent la raison des choix, à condition d'être maintenus | [Andrew Connell, ADR pour agents](https://www.andrewconnell.com/articles/architecture-decision-records-ai-agents/index.md) |
| Feuille de route en JSON, tout à `false`, une exigence par session | Évite l'abandon prématuré et la réécriture des exigences | [Anthropic, harnais pour agents longs](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) |
| Porte de compréhension en fin de jalon | Dette de compréhension et perte d'apprentissage quand on délègue sans relire | [Anthropic, étude sur les compétences](https://www.anthropic.com/research/AI-assistance-coding-skills) |
| Carte des modules avec entrées et sorties | Rendre la structure visible | [Modèle C4](https://c4model.com/introduction) |
| Skills au format `SKILL.md` | Format Codex | [Codex skills](https://developers.openai.com/codex/skills) |
| Claude Code lit `AGENTS.md` à défaut de `CLAUDE.md` | Compatibilité multi-agents | [Docs Claude Code](https://code.claude.com/docs/en/memory) |
| Diagnostic avant correction, arrêt après 2 corrections différentes du même échec | Règle de limitation des tentatives pour les agents bloqués | [su8.codes, agents en boucle](https://www.su8.codes/blog/coding-agent-stuck-in-loop-fix) |
| Arrêt si le même échec persiste après 3 modifications | Détecteur de boucle réelle dans un exemple de CI (3 déclenchements sur 40 exécutions, tous de vraies boucles) ; seuils présentés comme points de départ | [Doom Loop, Encyclopedia of Agentic Coding Patterns](https://www.aipatternbook.com/doom-loop) |
| Plafond de cycles par exigence (8) | Recommandations de 8 à 12 tours pour la correction de bugs ; source de praticien, pas un standard | [LLM CFO, contrôle des coûts](https://llmcfo.com/research/coding-agent-cost-control) |
| Relecteur en session neuve | Une relecture dans une session séparée détecte un peu mieux les erreurs injectées (F1 28,6 % contre 24,6 % pour une relecture dans la même session), donc un filtre modeste | [Cross-Context Review](https://arxiv.org/html/2603.12123v1) |
| Avis externe par un modèle d'une autre famille (`scripts/revue_externe.py`) | Hypothèse de travail : un relecteur d'une autre famille partage moins d'angles morts avec l'agent de code. Non mesuré ici ; à évaluer sur les premiers jalons (points BLOQUANT que seul l'avis externe a trouvés) | Aucune source mesurée |
| Sous-agents dans `.codex/agents/` du projet | Projet autonome : le dossier de projet prime sur `~/.codex/agents/` et n'est chargé que dans un projet de confiance | [Codex, configuration](https://learn.chatgpt.com/docs/config-file/config-basic) |
| Constat humain sur exemple réel, résultat des commandes collé tel quel | Un agent qui juge son propre travail déclare une amélioration à chaque cycle alors que 56 % des cycles n'en apportaient aucune (préprint, une seule configuration) | [Agent loops et stagnation](https://arxiv.org/pdf/2607.25152v1) |
| Script de périmètre déterministe | Vérification externe plutôt qu'un avis d'IA | Même source que ci-dessus |

Les règles de `decouper-jalons` (3 à 7 exigences, J0, J1 en tranche fine) sont des heuristiques de travail, pas des résultats publiés. Le traitement d'une exigence à la fois s'appuie sur le harnais Anthropic cité plus haut.

## Limites des preuves sur le développement piloté par les specs

Le principe (spécifier avant de coder, avec une validation humaine) est largement adopté, mais ses bénéfices sont peu mesurés :

- Une étude observationnelle de 88 052 pull requests ne trouve pas de baisse des défauts liée aux artefacts de spec ; elle mesure surtout des tickets liés, pas des outils de spec, et les spécifications y reflètent la complexité des tâches : [Hill, ESEM 2026](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84).
- Une comparaison appariée de 296 tâches de benchmark trouve +9,2 points de réussite aux tests pour un processus de type Spec Kit contre un prompt unique, sur de petits exercices et avec une spec générée par un modèle : [Specify First, Code Later](https://iscap.us/proceedings/2026/pdf/6729.pdf).

Ce noyau est donc une hypothèse à tester sur de vrais jalons (corrections par jalon, temps de validation, coût, défauts trouvés au constat), pas une méthode validée.

## Non testé

Les skills et les prompts n'ont pas encore été exécutés dans Codex. `revue_externe.py` et `bootstrap.sh` ont été testés sur un dossier d'essai et contre un faux serveur, pas encore avec la vraie API OpenRouter. À essayer sur un projet réel et à ajuster.
