#!/bin/sh
# Installe le noyau dans un projet sans rien écraser.
# Usage : sh bootstrap.sh /chemin/vers/le/projet
set -eu
dest="${1:?Usage: sh bootstrap.sh /chemin/vers/le/projet}"
src="$(cd "$(dirname "$0")" && pwd)"
[ -d "$dest" ] || { echo "Dossier introuvable : $dest"; exit 1; }

copier() { # copie chaque fichier de $1 vers $2 s'il n'existe pas déjà
  (cd "$1" && find . -type f -not -path "*/__pycache__/*" -not -name "*.pyc") | while IFS= read -r f; do f="${f#./}"
    if [ -e "$2/$f" ]; then
      echo "IGNORÉ (existe déjà) : $2/$f"
    else
      mkdir -p "$(dirname "$2/$f")"
      cp "$1/$f" "$2/$f"
      echo "copié : $2/$f"
    fi
  done
}

copier "$src/template" "$dest"
copier "$src/skills" "$dest/.agents/skills"
copier "$src/prompts" "$dest/prompts"

# .env local pour la revue externe : créé depuis .env.example, jamais versionné.
if [ ! -e "$dest/.env" ]; then
  cp "$dest/.env.example" "$dest/.env"
  chmod 600 "$dest/.env"
  echo "créé : $dest/.env (à remplir : OPENROUTER_API_KEY)"
else
  echo "IGNORÉ (existe déjà) : $dest/.env -> y ajouter OPENROUTER_API_KEY et REVIEW_MODEL (voir .env.example)"
fi
touch "$dest/.gitignore"
grep -qxF ".env" "$dest/.gitignore" || { echo ".env" >> "$dest/.gitignore"; echo "ajouté .env à $dest/.gitignore"; }

echo "Terminé. Reste à faire :"
echo "  1. Renseigner OPENROUTER_API_KEY dans $dest/.env"
echo "  2. Relire AGENTS.md et résoudre les [À TRANCHER]"
echo "  3. Ouvrir le projet dans Codex et l'approuver (les sous-agents de .codex/agents/ ne se chargent que dans un projet de confiance)"
