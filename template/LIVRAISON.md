# Livraison : [jalon]

Rapport d'une page, écrit pour Lucas (pas pour l'agent). Écrit par l'agent en fin de jalon, relu par Lucas avant toute fusion.

## Ce qui a changé

En termes d'entrées et de sorties, pas de liste de fichiers.

- ...

## Ce qui n'a volontairement pas changé

- ...

## Comment le constater

Une commande ou un scénario que Lucas lance lui-même sur l'exemple réel de `CONTRATS.md`, avec le résultat attendu.

- Commande : `...`
- Résultat attendu : ...
- Résultat obtenu par l'agent : ...

## Vérifications exécutées

Coller la fin de la sortie réelle de chaque commande, pas un résumé.

| Exigence | Commande | Sortie (dernières lignes) |
|---|---|---|
| J1-01 | | |

## À constater par Lucas

Exigences dont la vérification est manuelle (interface, clic, choix de dossier). L'agent ne les lance pas : `passes` reste à `false` jusqu'au constat de Lucas. Écrire « aucune » s'il n'y en a pas.

| Exigence | Étapes exactes | Résultat attendu | Constat de Lucas |
|---|---|---|---|
| J1-01 | | | |

## Périmètre

- Sortie de `verifier_perimetre.py` : ...
- Avis de `reviewer` (BLOQUANT, HORS PLAN, DETTE) : ...
- Avis externe (`revue_externe.py diff`) : ...

## Arrêts et blocages

Écrire « aucun » si le jalon est allé au bout. Sinon : commande, erreur, essais faits, information manquante.

## Décisions proposées

Décisions durables repérées, à confirmer ou refuser (voir `DECISIONS/`).

- ...

## Porte de compréhension

Trois questions auxquelles Lucas doit pouvoir répondre en une phrase chacune, avec la réponse de l'agent pour comparaison.

1. Qu'est-ce que ce jalon permet de faire de nouveau ?
2. Qu'est-ce qui pourrait casser, et comment le saurait-on ?
3. Qu'est-ce qui a failli entrer dans le jalon et en a été écarté ?

## Revue de Lucas

Laissé vide par l'agent. Rempli par Lucas, à la main ou avec le compagnon de validation, d'après `prompts/checklist-revue.md`.

- Résultat : validée | corrections | en attente
- Réponses aux étapes de revue : ...
- Corrections demandées (gravité : bloquant | majeur | cosmétique) : ...

| Mesure | Valeur |
|---|---|
| Minutes passées à valider | |
| Nombre de corrections demandées | |
| Dont bloquantes | |
