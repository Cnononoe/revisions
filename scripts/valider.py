"""Vérifie les données du site avant publication. Répond OK ou liste les erreurs (code de sortie 1)."""
import json, os, re, sys

if len(sys.argv) > 1:
    os.chdir(sys.argv[1])

err = []
def load(p):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        err.append(f"{p} : JSON invalide ({e})")
        return None

mat = load("data/matieres.json") or []
cat = load("data/catalogue.json") or []
jou = load("data/journal.json")
mids = {m.get("id") for m in mat}
if jou is not None and not isinstance(jou, list):
    err.append("data/journal.json doit être une liste")

ids = set()
for e in cat:
    i = e.get("id", "")
    if not re.fullmatch(r"[\w-]+", i or ""):
        err.append(f"catalogue : id invalide {i!r}"); continue
    if i in ids:
        err.append(f"catalogue : id en double {i}")
    ids.add(i)
    if e.get("matiere") not in mids:
        err.append(f"catalogue {i} : matière inconnue {e.get('matiere')!r} (ajoute-la à data/matieres.json)")
    if not os.path.exists(f"cours/{i}.json"):
        err.append(f"catalogue {i} : fichier cours/{i}.json absent")

for fn in sorted(os.listdir("cours")):
    if not fn.endswith(".json"):
        continue
    p = f"cours/{fn}"; c = load(p)
    if c is None:
        continue
    i = fn[:-5]
    if c.get("id") != i:
        err.append(f"{p} : id {c.get('id')!r} différent du nom du fichier")
    if i not in ids:
        err.append(f"{p} : absent de data/catalogue.json")
    for k in ("titre", "matiere", "chapitres", "quiz"):
        if not c.get(k):
            err.append(f"{p} : champ {k} manquant ou vide")
    for ch in c.get("chapitres", []):
        if not ch.get("titre") or not (ch.get("contenu") or ch.get("html")):
            err.append(f"{p} : chapitre incomplet")
    for s in c.get("quiz", []):
        if not s.get("titre") or not s.get("questions"):
            err.append(f"{p} : série de quiz incomplète")
        for q in s.get("questions", []):
            o = q.get("options")
            if not q.get("q") or not isinstance(o, list) or len(o) < 2 or not isinstance(q.get("bonne"), int) or not 0 <= q["bonne"] < len(o):
                err.append(f"{p} : question invalide « {str(q.get('q'))[:60]} »")
    for r in c.get("redaction", []):
        if not r.get("titre") or not r.get("enonce") or not (r.get("corrige") or r.get("corrigeHtml")):
            err.append(f"{p} : sujet de rédaction incomplet")
    for b in c.get("fiche", []):
        if not b.get("titre") or not isinstance(b.get("points"), list):
            err.append(f"{p} : encadré de fiche incomplet")
    if "html" in json.dumps(c.get("chapitres", [])) and not i.startswith("seed-"):
        if any(ch.get("html") for ch in c.get("chapitres", [])):
            err.append(f"{p} : le champ html est réservé aux cours d'origine")

if err:
    print("ERREURS :"); print("\n".join("- " + e for e in err)); sys.exit(1)
print(f"OK : {len(ids)} cours, {len(mat)} matières")
