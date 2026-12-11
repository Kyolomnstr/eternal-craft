"""Ecrit tools/bestiaire_donnees.json : noms, oeufs, butin, vie et biomes des creatures du bestiaire.

    python tools/bestiaire_extraire.py <ids.txt> <client.jar de Minecraft 1.20.1> [ents.json]

Lit les jars de minecraft/mods (noms et tables de butin). ents.json, facultatif, vient du registre d'un serveur
de test : {"mod:creature": {"hp": .., "atk": .., "egg": .., "biomes": [..]}}.
"""
import glob
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ids = set(Path(sys.argv[1]).read_text(encoding="utf-8").split())
registre = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")) if len(sys.argv) > 3 else {}
loot, fr, en = {}, {}, {}


def objets(o, out):
    if isinstance(o, dict):
        if str(o.get("type", "")).endswith("item") and ":" in str(o.get("name", "")):
            out.append(o["name"])
        for v in o.values():
            objets(v, out)
    elif isinstance(o, list):
        for v in o:
            objets(v, out)


def lire(z):
    for n in z.namelist():
        if n.endswith(".jar"):
            lire(zipfile.ZipFile(io.BytesIO(z.read(n))))
            continue
        m = re.match(r"data/([^/]+)/loot_tables/entities/(.+)\.json$", n)
        g = re.match(r"assets/[^/]+/lang/(en_us|fr_fr)\.json$", n)
        if not (m or g):
            continue
        try:
            o = json.loads(z.read(n).decode("utf-8-sig"))
        except ValueError:
            continue
        if m:
            liste = []
            objets(o, liste)
            loot[f"{m[1]}:{m[2]}"] = list(dict.fromkeys(liste))
        else:
            (en if g[1] == "en_us" else fr).update({k: v for k, v in o.items() if isinstance(v, str)})


for j in [sys.argv[2], *glob.glob(str(ROOT / "minecraft/mods/*.jar"))]:
    lire(zipfile.ZipFile(j))

# objets trop rares ou sans interet pour etre offerts a chaque chasse
PAS_OFFERT = re.compile(r"trophy|music_disc|head|skull|totem|star$|trident|_sword|_axe|_bow|helmet|chestplate|leggings|boots|poisonous|_bucket|rifle|claymore|kimono|_hat$|scepter|sword|scimitar|bow$|shield|staff|wand|cudgel|pickaxe|mask|spear|visage|fissile_core")


def cle_objet(i):
    for t in ("item", "block"):
        k = f"{t}.{i.replace(':', '.').replace('/', '.')}"
        if k in en:
            return k
    return None


src = (ROOT / "tools/quetes_bestiaire.py").read_text(encoding="utf-8")
out = {}
for bloc in re.finditer(r'\("\w+", "[^"]*", "[^"]*", "([a-z_*]+)", """\n(.*?)"""', src, re.S):
    for ligne in bloc[2].strip().splitlines():
        e = ligne.split()[0]
        e = e if ":" in e else f"{bloc[1]}:{e}"
        ns, p = e.split(":")
        k = f"entity.{ns}.{p}"
        r = registre.get(e, {})
        if registre and not r:
            print("ABSENT DU REGISTRE", e)
        oeuf = r.get("egg") or next((x for x in (f"{ns}:{p}_spawn_egg", f"{ns}:spawn_egg_{p}", f"{ns}:{p}_se", f"{ns}:{p}_egg") if x in ids), None)
        butin = [i for i in loot.get(e, []) if i in ids and cle_objet(i)]
        d = {"en": en.get(k, p.replace("_", " ").title()), "jeu": k in en and (ns == "minecraft" or k in fr),
             "oeuf": oeuf, "butin": [cle_objet(i) for i in butin[:4]],
             "don": next((i for i in butin if not PAS_OFFERT.search(i)), None),
             "biomes": [b for b in ("biome." + x.replace(":", ".") for x in r.get("biomes", [])) if b in en][:4]}
        if r.get("hp", 0) > 0:
            d["vie"], d["degats"] = round(r["hp"], 1), round(r.get("atk", 0), 1)
        out[e] = {a: b for a, b in d.items() if b}
(ROOT / "tools/bestiaire_donnees.json").write_text(
    "{\n" + ",\n".join(f" {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in sorted(out.items())) + "\n}\n",
    encoding="utf-8", newline="\n")
print(len(out), "creatures ;", sum("oeuf" in d for d in out.values()), "avec oeuf ;", sum("don" in d for d in out.values()), "avec don")
