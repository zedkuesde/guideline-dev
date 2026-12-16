#!/usr/bin/env python3
"""Revue indépendante par un modèle d'une autre famille, via OpenRouter.

Usage (depuis la racine du projet) :
  python3 scripts/revue_externe.py cadrage
  python3 scripts/revue_externe.py plan plans/PLAN-J1.md
  python3 scripts/revue_externe.py diff plans/PLAN-J1.md [branche_de_base]

Configuration : fichier .env à la racine du projet (modèle : .env.example).
Options : REVIEW_MODEL, REVIEW_MAX_CHARS (défaut 60000), REVIEW_MAX_TOKENS
(défaut 8000), REVIEW_REASONING (défaut low, off pour désactiver).
Ne modifie aucun fichier. Le texte lu est envoyé à OpenRouter : ne pas y
mettre de secret ni de données personnelles.
"""
import json
import os
import pathlib
import subprocess
import sys
import urllib.error
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parent.parent
URL = os.environ.get("OPENROUTER_URL", "https://openrouter.ai/api/v1/chat/completions")

CONSIGNES = {
    "cadrage": (
        "Tu es un relecteur indépendant. Tu reçois PITCH.md, CONTRATS.md, la feuille de route "
        "et l'index des décisions d'un nouveau projet, avant tout code. Réponds en français, "
        "15 lignes maximum, en trois listes : INCOHÉRENCES (contradictions entre fichiers, "
        "règle dupliquée, élément du MVP sans fiche de contrat, exigence sans vérification "
        "exécutable), TROP GROS (éléments du MVP qui pourraient passer hors périmètre, jalons "
        "trop larges), QUESTIONS POUR LUCAS (simples, sans jargon). Cite le passage concerné. "
        "N'invente rien : si une information manque, dis-le. N'écris pas de code."
    ),
    "plan": (
        "Tu es un relecteur indépendant. Tu reçois PITCH.md, CONTRATS.md, la feuille de route, "
        "l'index des décisions et un plan de jalon. Réponds en français, 15 lignes maximum, en "
        "trois listes : BLOQUANT (le plan contredit le pitch, un contrat ou une décision, touche "
        "le hors-périmètre, ou une exigence n'a pas de vérification exécutable), RISQUES "
        "(hypothèses fragiles, oublis), QUESTIONS POUR LUCAS (simples, sans jargon). Cite le "
        "passage concerné. N'invente rien : si une information manque, dis-le. N'écris pas de code."
    ),
    "diff": (
        "Tu es un relecteur indépendant. Tu reçois PITCH.md, CONTRATS.md, l'index des décisions, "
        "le plan du jalon et le diff réalisé. Réponds en français, trois listes de 15 lignes "
        "maximum : BLOQUANT (données, sécurité, vie privée, régression, entrée ou sortie "
        "différente de CONTRATS.md, décision non respectée), HORS PLAN (fichier, module ou "
        "dépendance absent du plan, ou élément du hors-périmètre du pitch), DETTE (le reste, sans "
        "refactoring de style). Donne fichier et ligne quand c'est possible. N'affirme jamais "
        "qu'un test passe : tu ne les as pas exécutés. Si une liste est vide, écris « rien »."
    ),
}


def erreur(message, code=1):
    print(f"revue_externe : {message}", file=sys.stderr)
    sys.exit(code)


def charger_env():
    """Lit .env à la racine du projet sans écraser l'environnement existant."""
    fichier = RACINE / ".env"
    if not fichier.exists():
        return
    for ligne in fichier.read_text(encoding="utf-8").splitlines():
        ligne = ligne.strip()
        if not ligne or ligne.startswith("#") or "=" not in ligne:
            continue
        cle, valeur = ligne.split("=", 1)
        cle = cle.removeprefix("export ").strip()
        valeur = valeur.strip().strip('"').strip("'")
        if valeur and cle not in os.environ:
            os.environ[cle] = valeur


def entier_env(nom, defaut):
    """Lit un entier dans l'environnement (après chargement de .env)."""
    valeur = os.environ.get(nom, "")
    if not valeur:
        return defaut
    try:
        return int(valeur)
    except ValueError:
        erreur(f"{nom} doit être un nombre entier (valeur lue : {valeur}).", 2)


def lire(chemin):
    fichier = pathlib.Path(chemin)
    if not fichier.is_absolute():
        fichier = RACINE / fichier
    if not fichier.exists():
        return f"### {chemin}\n(absent)"
    return f"### {chemin}\n{fichier.read_text(encoding='utf-8')}"


def diff_git(base):
    r = subprocess.run(["git", "diff", "--no-color", f"{base}...HEAD"],
                       cwd=RACINE, capture_output=True, text=True)
    if r.returncode != 0:
        erreur(f"git diff impossible avec la base « {base} » : {r.stderr.strip()}")
    if not r.stdout.strip():
        erreur(f"diff vide entre {base} et HEAD : rien à relire.")
    return "### DIFF\n" + r.stdout


def decisions():
    """Fichiers de décisions numérotés (le modèle 0000 est exclu)."""
    dossier = RACINE / "DECISIONS"
    if not dossier.is_dir():
        return []
    fichiers = sorted(f for f in dossier.glob("[0-9]*.md") if not f.name.startswith("0000-"))
    return [lire(f.relative_to(RACINE).as_posix()) for f in fichiers]


def construire(mode, args):
    socle = ["PITCH.md", "CONTRATS.md", "DECISIONS/README.md"]
    if mode == "cadrage":
        return [lire(p) for p in socle] + decisions() + [lire("FEUILLE_DE_ROUTE.json")]
    if not args:
        erreur(f"le mode « {mode} » demande le chemin du plan (ex. plans/PLAN-J1.md).", 2)
    plan = args[0]
    plan_path = pathlib.Path(plan)
    if not plan_path.is_absolute():
        plan_path = RACINE / plan
    if not plan_path.exists():
        erreur(f"plan introuvable : {plan}", 2)
    parts = [lire(p) for p in socle] + decisions() + [lire(plan_path)]
    if mode == "plan":
        parts.append(lire("FEUILLE_DE_ROUTE.json"))
    else:
        parts.append(diff_git(args[1] if len(args) > 1 else "main"))
    return parts


def appeler(modele, consigne, texte, max_tokens):
    cle = os.environ.get("OPENROUTER_API_KEY", "")
    if not cle:
        erreur("clé absente : renseigner OPENROUTER_API_KEY dans .env (voir .env.example).", 2)
    requete_json = {
        "model": modele,
        "max_tokens": max_tokens,
        "messages": [{"role": "system", "content": consigne},
                     {"role": "user", "content": texte}],
    }
    effort = os.environ.get("REVIEW_REASONING", "low")
    if effort != "off":
        requete_json["reasoning"] = {"effort": effort}
    corps = json.dumps(requete_json).encode("utf-8")
    requete = urllib.request.Request(URL, corps, {
        "Authorization": "Bearer " + cle, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(requete, timeout=180) as reponse:
            return json.load(reponse)
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        indice = " (crédits insuffisants sur OpenRouter ?)" if e.code == 402 else ""
        erreur(f"erreur HTTP {e.code}{indice} : {detail}")
    except (urllib.error.URLError, TimeoutError) as e:
        erreur(f"réseau indisponible : {e}")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in CONSIGNES:
        print(__doc__)
        sys.exit(2)
    mode, args = sys.argv[1], sys.argv[2:]
    charger_env()
    max_chars = entier_env("REVIEW_MAX_CHARS", 60_000)
    max_tokens = entier_env("REVIEW_MAX_TOKENS", 8000)
    modele = os.environ.get("REVIEW_MODEL", "anthropic/claude-sonnet-5.5")
    texte = "\n\n".join(construire(mode, args))
    if len(texte) > max_chars:
        print(f"revue_externe : ATTENTION, texte tronqué ({len(texte)} > {max_chars} "
              "caractères) : la revue est partielle. Augmenter REVIEW_MAX_CHARS dans .env "
              "ou réduire le jalon.", file=sys.stderr)
        texte = texte[:max_chars] + "\n[TEXTE TRONQUÉ]"
    data = appeler(modele, CONSIGNES[mode], texte, max_tokens)
    try:
        print(data["choices"][0]["message"]["content"])
    except (KeyError, IndexError, TypeError):
        erreur(f"réponse inattendue : {json.dumps(data)[:500]}")
    if data["choices"][0].get("finish_reason") == "length":
        print("revue_externe : ATTENTION, réponse coupée par la limite de tokens "
              f"({max_tokens}). Relancer avec REVIEW_MAX_TOKENS plus grand dans .env.",
              file=sys.stderr)
    u = data.get("usage") or {}
    print(f"revue_externe : modèle={data.get('model', modele)} "
          f"tokens_entrée={u.get('prompt_tokens')} tokens_sortie={u.get('completion_tokens')} "
          f"coût={u.get('cost')}", file=sys.stderr)


if __name__ == "__main__":
    main()
