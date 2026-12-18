# AGENTS.md

Fichier relu et validé par Lucas. Court par construction : n'y mettre que ce que l'agent ne peut pas déduire du code. Limite indicative : 60 lignes.

## Projet

- Objectif et périmètre : voir `PITCH.md`. En cas de doute sur ce qui est dans le MVP, `PITCH.md` fait foi.
- [À TRANCHER] Stack et versions : ...

## Commandes

- Installer : [À TRANCHER] `...`
- Tests : [À TRANCHER] `...`
- Lint / types : [À TRANCHER] `...`
- Lancer en local : [À TRANCHER] `...`

## Documents du projet

- `PITCH.md` : problème, MVP, hors-périmètre.
- `CONTRATS.md` : entrées, sorties et règles de chaque fonction ou module, avec un exemple réel.
- `FEUILLE_DE_ROUTE.json` : exigences par jalon. Seul `passes` peut être modifié, et seulement après une vérification réellement exécutée.
- `DECISIONS/` : décisions durables, indexées dans `DECISIONS/README.md`. Une règle métier n'existe qu'à cet endroit : ailleurs, on cite son identifiant (ex. D-0003), on ne la recopie pas.
- `DESIGN.md` (s'il existe) : apparence de l'interface. À lire avant toute tâche d'interface. Ne pas ajouter de couleur, de police ou de composant qui n'y figure pas sans demander.
- `plans/` : plans jetables, supprimés à la fusion.
- `LIVRAISON.md` : rapport de fin de jalon, écrit pour Lucas.

## Façon de travailler

- Un seul jalon par session, sur une branche dédiée, avec un commit propre avant de commencer. Lire `PITCH.md`, `CONTRATS.md` et le jalon courant avant tout plan.
- Si le dépôt n'a aucun commit ou si des fichiers du projet ne sont pas suivis : sans demander, fais un commit initial « Cadrage initial » de ces fichiers, en excluant `.env` et `.DS_Store` (ajoute-les à `.gitignore` s'ils n'y sont pas), puis crée la branche `codex/jx` du jalon. Montre ensuite à Lucas la liste des fichiers commités. Ne commite jamais `.env`. Ne pousse rien et ne fusionne jamais sans l'accord de Lucas.
- Écrire le plan dans `plans/`. Avant de coder, demander l'avis du sous-agent `plan_checker` puis l'avis externe (`python3 scripts/revue_externe.py plan plans/PLAN-Jx.md`, autre famille de modèle), joindre les deux avis au plan, puis attendre la validation de Lucas.
- Si `revue_externe.py` échoue (clé, crédits, réseau refusé), le dire à Lucas avec le message exact. Ne jamais simuler cet avis ni passer sans le signaler.
- Ne prendre qu'une exigence à la fois dans `FEUILLE_DE_ROUTE.json`, puis passer à la suivante sans s'arrêter, jusqu'à la fin du jalon (sauf règle d'arrêt).
- Sous-agents de `.codex/agents/` : `plan_checker` avant de coder, `reviewer` en fin de jalon. Les autres seulement si Lucas le demande.

## Vérifications manuelles

Règle de départ, à ajuster après J1 (le coût réel en jetons n'est pas encore mesuré).

- Ne pas piloter le navigateur ni analyser des captures d'écran : c'est coûteux en jetons. Ne lancer que les vérifications en console.
- Une exigence dont la vérification est un scénario manuel (interface, clic, choix de dossier, bouton) n'est pas lancée : laisser `passes` à `false`, la lister dans « À constater par Lucas » de `LIVRAISON.md` avec les étapes exactes et le résultat attendu, puis passer à l'exigence suivante.
- Ne cocher `passes` d'une exigence manuelle qu'après que Lucas a communiqué son constat. Ne jamais la cocher sur une supposition.
- Si une exigence a une partie en console et une partie manuelle, lancer la partie console et laisser le reste à Lucas.
- Apparence : Lucas regarde le rendu et envoie des captures de ce qui ne va pas. Corriger d'après ces captures, sans ouvrir le navigateur. Si l'outil doit s'ouvrir sur un téléphone, le serveur local écoute sur le réseau, et le plan indique l'adresse et le port.

## Délégation à un sous-agent

- Un sous-agent ne voit pas la conversation. Le message de délégation contient toujours : l'exigence (identifiant et phrase), les fichiers à lire, à modifier et à créer (en les distinguant : un fichier à créer n'existe pas encore), les contrats concernés, la commande de vérification exacte, et ce qui est interdit (autres fichiers, vrais fichiers de la plateforme).
- Ne pas déléguer ce qui se règle en quelques lignes soi-même.
- Si un sous-agent échoue ou ne change rien, ne pas relancer à l'identique : corriger d'abord le message. Après deux échecs sur la même exigence, s'arrêter et citer l'erreur mot pour mot.
- Lancer les tests ciblés seulement. La suite complète se lance une fois, avant la livraison.

## Règles d'arrêt

Seuils de départ, à ajuster après les premiers jalons.

- Avant de corriger un échec : lire l'erreur, formuler une hypothèse, la vérifier par une commande. Pas de nouvel essai à l'aveugle.
- Arrêt après 2 corrections différentes du même échec, ou si le même échec persiste après 3 modifications consécutives.
- Arrêt après 8 cycles modification-test sur une même exigence.
- Si l'exigence et un test se contredisent : ne pas modifier le test, s'arrêter et poser la question. Ne jamais supprimer ni désactiver un test pour le faire passer.
- À l'arrêt : ne plus rien modifier. Écrire dans `LIVRAISON.md` la commande, l'erreur, les essais faits et l'information qui manque à Lucas.
- Lancer les tests en mode court (ex. `--maxfail=3`, `--bail`) et ne relire que la fin d'une longue sortie.

## Garde-fous

- Toujours : lancer les vérifications en console avant de déclarer une exigence terminée (une exigence manuelle reste « à constater par Lucas ») ; mettre à jour `CONTRATS.md` si une entrée ou une sortie change.
- Demander d'abord : nouvelle dépendance, nouveau module ou sous-système absent de `PITCH.md` et de la feuille de route, changement d'une règle qui figure dans `DECISIONS/`, toute suppression de fichier ou de données.
- Jamais : modifier le hors-périmètre de `PITCH.md`, fusionner ou pousser sur `main` sans validation de Lucas, lire, afficher ou modifier `.env`.

## Journal de décisions

À la fin d'un plan ou d'un jalon, repérer les décisions durables (règle métier, choix d'architecture, exclusion de périmètre). Pour chacune : la justifier en une phrase, demander confirmation à Lucas, puis seulement écrire `DECISIONS/NNNN-titre.md` d'après `DECISIONS/0000-modele.md` et mettre à jour l'index. Une proposition sans réponse reste ouverte : ne pas la considérer comme refusée.

## Fin de jalon

Lancer `python3 scripts/verifier_perimetre.py plans/PLAN-Jx.md`, puis le sous-agent `reviewer` sur le diff et l'avis externe (`python3 scripts/revue_externe.py diff plans/PLAN-Jx.md`). Écrire `LIVRAISON.md` d'après le modèle (sorties réelles des vérifications, exigences à constater par Lucas, écarts, avis des deux relecteurs), mettre à jour `avancement.md` (statut, branche, PR, prochaine action) et s'arrêter. Lucas constate le résultat sur l'exemple réel avant toute fusion.
