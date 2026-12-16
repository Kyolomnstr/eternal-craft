"""Controle automatique du livre (0.11.1), lance par quetes.py avant d'ecrire les fichiers : il arrete tout en cas d'erreur.

1. Langues : l'anglais (en_us) est la base complete, le francais (fr_fr) a exactement les memes cles ;
   pas de francais dans en_us, pas d'anglais dans fr_fr.
2. Aucun texte ecrit en dur dans les chapitres : tout passe par une cle {eternalcraft.*}.
3. Images avec du texte (titres de chapitre et de section) : une version anglaise (par defaut) et une version
   francaise de meme nom dans chapitres/fr_fr/ ; les chapitres ne citent que la version anglaise.
4. Structure : dependances connues, pas de boucle, min_required_dependencies coherent, au moins une quete
   obligatoire par chapitre (sinon FTB Quests le marque fini des la premiere quete), pas d'objet impossible."""
import re
from pathlib import Path

NU = re.compile(r"&#[0-9A-Fa-f]{6}|&.")
CLE = re.compile(r"\{[A-Za-z0-9_.:-]+\}")
# Mots qui ne peuvent etre que du francais (dans en_us) ou que de l'anglais (dans fr_fr).
FRANCAIS = re.compile(r"[éèêàçùœâîôûë]|\b(le|les|des|du|une|avec|pour|dans|sont|ton|ta|tes|leur|qui|plus|tout)\b", re.I)
ANGLAIS = re.compile(r"\b(the|and|with|your|you|this|that|from|into|which|when)\b", re.I)
# Noms propres ou mots communs aux deux langues (verifies a la main).
NOMS = re.compile(r"S'Mog|Wistiver|Gaïa|Ur-Ghast|Kelvin|Blud|Duskrok|Hellrok|Gundalf|Merlin|Circ[eé]|Gob|Naga|"
                  r"Pok[eé]|Caf[eé]|Rosé|Clich[eé]|Na[iï]ve|Fianc[eé]|Entr[eé]e|Purée|Saut[eé]|Flamb[eé]|Crème|Br[uû]l[eé]e|"
                  r"Ender|Create|Botania|Mekanism|Malum|Embers|Hexerei|Quark|Farmer's Delight|Nether's Delight|"
                  r"Savage and Ravage|Hearth and Home|Critters and Companions|Farm and Charm|Gardens of the Dead|Deeper and Darker|"
                  r"Crafts and Additions|On the Dynamics of Integration|Dragons Plus|The Twilight Forest|The Aether|The Undergarden|The Bumblezone|The End|The Lost Aether|Ad Astra|Alex's",
                  re.I)
# Objets sans recette, butin ni source dans ce pack (recette du mod desactivee ou cassee) : jamais dans une quete.
IMPOSSIBLES = {
    "create:refined_radiance", "create:shadow_steel", "forbidden_arcanus:reinforced_deorum_blacksmith_gavel",
    "forbidden_arcanus:reinforced_deorum_pickaxe", "forbidden_arcanus:reinforced_deorum_sword",
    "forbidden_arcanus:reinforced_deorum_axe", "forbidden_arcanus:reinforced_deorum_shovel",
    "forbidden_arcanus:reinforced_deorum_hoe", "undergarden:masticator_scales", "undergarden:masticated_chestplate",
    "enlightened_end:chorus_soup", "enlightened_end:adamantite_knife", "nourished_nether:nether_reactor_core",
    "nourished_nether:strange_elixir", "productivetrees:pollen_sifter", "woodworks:sawmill",
    "ad_astra:earth_globe", "ad_astra:moon_globe", "ad_astra:mars_globe", "ad_astra:venus_globe",
    "ad_astra:mercury_globe", "ad_astra:glacio_globe",
}
AVEC_TEXTE = re.compile(r"/chapitres/((titre|section)_[^/]+)\.png$")


def _textes(v, cle=""):
    """Tous les textes affiches d'un chapitre : (champ, valeur)."""
    if isinstance(v, dict):
        for k, x in v.items():
            if k in ("title", "subtitle", "description", "hover", "text"):
                for s in (x if isinstance(x, list) else [x]):
                    if isinstance(s, str):
                        yield k, s
            else:
                yield from _textes(x, k)
    elif isinstance(v, list):
        for x in v:
            yield from _textes(x, cle)


def _en_dur(s):
    s = NU.sub("", s)
    if s.startswith("{image:"):
        return ""
    reste = CLE.sub("", s)
    return reste if re.search(r"[A-Za-zÀ-ÿ]{2,}", re.sub(r"\b[IVX]+\b", "", reste)) else ""


def verifie(M, chaps, images: Path):
    err = []
    en, fr = M.LANG["en_us"], M.LANG["fr_fr"]
    for k in sorted(set(en) ^ set(fr)):
        err.append(f"cle presente dans une seule langue : {k}")
    for k in sorted(set(en) & set(fr)):
        e, f = NOMS.sub("", NU.sub("", en[k])), NOMS.sub("", NU.sub("", fr[k]))
        if not NU.sub("", en[k]).strip():
            err.append(f"texte anglais vide : {k}")
        m = FRANCAIS.search(e)
        if m:
            err.append(f"francais dans en_us ({m.group(0)!r}) : {k} = {en[k][:80]}")
        m = ANGLAIS.search(f)
        if m:
            err.append(f"anglais dans fr_fr ({m.group(0)!r}) : {k} = {fr[k][:80]}")
    ids = {}
    for c in chaps:
        for q in c.quests:
            ids[q["id"]] = (c, q)
    for c in chaps:
        for champ, s in _textes({"title": c.title, "subtitle": c.subtitle, "quests": c.quests}):
            r = _en_dur(s)
            if r:
                err.append(f"texte en dur dans {c.key} ({champ}) : {r[:60]!r}")
        for im in c.images:
            chemin = im.get("image", "")
            if "/fr_fr/" in chemin:
                err.append(f"{c.key} cite une image francaise : {chemin}")
            m = AVEC_TEXTE.search(chemin)
            if m:
                for f in (images / "chapitres" / f"{m.group(1)}.png", images / "chapitres" / "fr_fr" / f"{m.group(1)}.png"):
                    if not f.exists():
                        err.append(f"image avec texte sans sa version {f.parent.name} : {f.name}")
        if c.quests and all(q.get("optional") for q in c.quests):
            err.append(f"chapitre sans quete obligatoire (fini des la premiere quete) : {c.key}")
        for q in c.quests:
            deps = q.get("dependencies", [])
            for d in deps:
                if d not in ids:
                    err.append(f"dependance inconnue dans {c.key} : {q['id']} -> {d}")
            if q.get("min_required_dependencies", 0) > len(deps):
                err.append(f"min_required_dependencies trop grand dans {c.key} : {q['id']}")
            for t in q["tasks"]:
                i = t.get("item")
                i = i.get("id") if isinstance(i, dict) else i
                if i in IMPOSSIBLES:
                    err.append(f"objet impossible a obtenir dans {c.key} : {i}")
    etat = {}

    def boucle(i, pile):
        if etat.get(i) == 2:
            return
        if etat.get(i) == 1:
            err.append("boucle de dependances : " + " -> ".join(pile[pile.index(i):] + [i]))
            return
        etat[i] = 1
        for d in ids[i][1].get("dependencies", []):
            if d in ids:
                boucle(d, pile + [i])
        etat[i] = 2

    for i in ids:
        boucle(i, [])
    if err:
        raise SystemExit(f"controle du livre : {len(err)} erreur(s)\n  " + "\n  ".join(err[:200]))
    return len(ids)
