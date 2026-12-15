# Contrats : entrées, sorties, règles

Une fiche par fonction ou module. Les règles métier ne sont pas recopiées : on cite l'identifiant de `DECISIONS/`. Un exemple réel (donnée vraie, anonymisée si besoin) est obligatoire, car c'est lui qui rend la fiche vérifiable.

## Carte

Modifier ce schéma quand une fiche est ajoutée ou change d'entrée ou de sortie.

```mermaid
flowchart LR
    U[Utilisateur] --> A[C-01 Nom du module]
    A --> B[C-02 Autre module]
    B --> S[(Stockage ou service externe)]
```

## Fiches

### C-01 : [Nom]

- Rôle : une phrase.
- Statut : `cœur du MVP` ou `hors-périmètre` (voir `PITCH.md`).
- Reçoit de : [source]. Alimente : [destination].

Entrées

| Nom | Type | Source | Obligatoire |
|---|---|---|---|
| | | | |

Sorties

| Nom | Type | Destinataire |
|---|---|---|
| | | |

Règles : D-0000 (titre court). Cas d'erreur : ce que la fonction renvoie ou fait en cas d'échec.

Exemple réel

- Entrée : ...
- Sortie attendue : ...

Test associé : `chemin/vers/le_test` (couvre : ...)

Dernière modification : date, jalon.
