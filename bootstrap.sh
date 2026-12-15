#!/bin/sh
# Installe le noyau dans un projet sans rien écraser.
# Usage : ./bootstrap.sh /chemin/vers/le/projet
set -eu
dest="${1:?Usage: ./bootstrap.sh /chemin/vers/le/projet}"
src="$(cd "$(dirname "$0")" && pwd)"
[ -d "$dest" ] || { echo "Dossier introuvable : $dest"; exit 1; }

copier() { # copie chaque fichier de $1 vers $2 s'il n'existe pas déjà
  (cd "$1" && find . -type f) | while IFS= read -r f; do f="${f#./}"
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
echo "Terminé. Relire AGENTS.md et résoudre les [À TRANCHER]."
