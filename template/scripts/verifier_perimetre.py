#!/usr/bin/env python3
"""Compare les fichiers modifiés au plan du jalon.

Usage : python3 scripts/verifier_perimetre.py plans/PLAN-J2.md [branche_de_base]

Lit la section « Fichiers prévus » du plan : chaque chemin entre accents graves
est autorisé (un chemin finissant par / autorise tout son dossier, les jokers *
sont acceptés). Liste ensuite les fichiers modifiés par rapport à la branche de
base (défaut : main) et dans l'arbre de travail. Code de sortie 1 s'il existe des
fichiers hors plan. Aucune IA : vérification déterministe.
"""
import fnmatch
import re
import subprocess
import sys

TOUJOURS_AUTORISES = ("plans/", "LIVRAISON.md", "FEUILLE_DE_ROUTE.json", "CONTRATS.md", "DECISIONS/")


def sortie(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def chemins_prevus(plan):
    texte = open(plan, encoding="utf-8").read()
    m = re.search(r"^##\s+Fichiers prévus\s*$(.*?)(?=^##\s|\Z)", texte, re.S | re.M)
    if not m:
        sys.exit("Section « Fichiers prévus » introuvable dans " + plan)
    return re.findall(r"`([^`]+)`", m.group(1))


def autorise(f, prevus):
    for p in list(prevus) + list(TOUJOURS_AUTORISES):
        if p.endswith("/") and f.startswith(p):
            return True
        if f == p or fnmatch.fnmatch(f, p):
            return True
    return False


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    plan = sys.argv[1]
    base = sys.argv[2] if len(sys.argv) > 2 else "main"
    prevus = chemins_prevus(plan)
    if not prevus:
        sys.exit("Aucun chemin entre accents graves dans « Fichiers prévus » : plan inutilisable.")
    modifies = set(sortie(["git", "diff", "--name-only", base + "...HEAD"]).split())
    modifies |= set(sortie(["git", "diff", "--name-only"]).split())
    modifies |= set(l[3:] for l in sortie(["git", "status", "--porcelain"]).splitlines())
    hors = sorted(f for f in modifies if not autorise(f, prevus))
    print(f"Fichiers modifiés : {len(modifies)} ; prévus par le plan : {len(prevus)}")
    if hors:
        print("HORS PLAN :")
        for f in hors:
            print("  -", f)
        sys.exit(1)
    print("Aucun fichier hors plan.")


if __name__ == "__main__":
    main()
