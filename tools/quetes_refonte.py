"""Refonte du livre de quetes (0.11.0), appliquee a tous les chapitres apres leur ecriture :
1. un objet n'est demande qu'a un seul endroit (le Recueil renvoie aux chapitres des mods par des liens) ;
2. les collections de petits carres deviennent quelques quetes a plusieurs taches ;
3. chaque section a une ligne principale droite et bien visible, les quetes secondaires autour ;
4. chaque section est dans un cadre, avec son titre, une banniere en haut et un decor au fond ;
5. les etapes principales disent comment faire et quoi faire ensuite, et leur recompense aide pour la suite.

Les IDs sont gardes : une collection reprend l'ID de son premier carre, et chaque tache garde la sienne."""
import json
import math
import re
from pathlib import Path

NU = re.compile(r"&#[0-9A-Fa-f]{6}|&.")
# Grilles dont chaque objet reste une quete a part : armes et trophees de boss.
A_PART = {
    "crepuscule": ("Les quatre arcs", "Les lames du Crépuscule", "Les sceptres de la Liche"),
    "aether": ("Les armes célestes",), "reliques": ("Les armes des noyés",), "botania": ("Les armes de la nature",),
    "malum": ("Les armes du jugement",), "trophees": ("*",), "armes": ("*",), "boss": ("*",),
    "terramity": ("Les armes de poing", "Les fusils", "Les fusils à pompe", "Les lames de légende",
                  "Les armes improbables", "Les sceptres et les tomes"),
}
RECUEIL = {"armurerie", "arsenal", "herbier", "potager", "arboretum", "rucher", "aquarium", "grande_table",
           "discotheque", "trophees", "delices"}
MAX_TACHES = 10


def _texte(M, q, lang):
    return NU.sub("", M.LANG[lang].get(q.get("title", "")[len("{"):-1], "")).strip()


def _objets(q):
    return [t["item"] for t in q["tasks"] if t["type"] == "item" and isinstance(t["item"], str)]


# ------------------------------------------------------------------ 1. doublons
def doublons(M, chaps):
    """Retire les carres dont l'objet est deja demande ailleurs. Renvoie (retires, liens)."""
    grille = {i for c in chaps for l in c.grids.values() for i in l}
    vus = {}  # objet -> (rang, chapitre, quete)
    ensembles = {}  # ensemble d'objets -> quete d'un chapitre de mod
    for c in chaps:
        for q in c.quests:
            rang = 0 if q["id"] not in grille else (2 if c.key not in RECUEIL else 3)
            for o in _objets(q):
                if o not in vus or rang < vus[o][0]:
                    vus[o] = (rang, c.key, q["id"])
            if c.key not in RECUEIL and _objets(q):
                ensembles.setdefault(frozenset(_objets(q)), q["id"])
    retires = liens = 0
    for c in chaps:
        c.liens = {}
        for hub, l in c.grids.items():
            for i in list(l):
                q = next(q for q in c.quests if q["id"] == i)
                obs = _objets(q)
                if len(obs) != len(q["tasks"]):
                    continue
                cible = None
                if c.key in ("armurerie", "arsenal"):
                    cible = ensembles.get(frozenset(obs))
                    if not cible:
                        continue
                elif len(obs) > 1 or vus[obs[0]][2] == i:
                    continue
                if cible:
                    c.liens.setdefault(hub, []).append({
                        "id": M.qid(c.key, "lien", i), "linked_quest": cible, "x": 0.0, "y": 0.0,
                        "shape": "rsquare", "size": q.get("size", 0.9)})
                    liens += 1
                else:
                    retires += 1
                l.remove(i)
                c.quests.remove(q)
                c.section_of.pop(i, None)
    return retires, liens


# ------------------------------------------------------------------ 2. collections
def collections(M, c):
    """Reunit les carres d'une grille en quetes de collection (au plus MAX_TACHES objets chacune)."""
    par_id = {q["id"]: q for q in c.quests}
    n_avant = n_apres = 0
    for hub, l in c.grids.items():
        titre = _texte(M, par_id[hub], "fr_fr")
        garde = A_PART.get(c.key, ())
        if "*" in garde or titre in garde:
            continue
        a_grouper = [i for i in l if len(par_id[i]["tasks"]) == 1 and "title" not in par_id[i]
                     and not any(re.search(r"_sword$", o) for o in _objets(par_id[i]))]
        if len(a_grouper) < 2:
            continue
        n = math.ceil(len(a_grouper) / MAX_TACHES)
        taille, reste = divmod(len(a_grouper), n)
        debut, groupes = 0, []
        for k in range(n):
            fin = debut + taille + (k < reste)
            groupes.append(a_grouper[debut:fin])
            debut = fin
        en = _texte(M, par_id[hub], "en_us")
        for k, ids in enumerate(groupes):
            q = par_id[ids[0]]
            num = f" ({k + 1}/{n})" if n > 1 else ""
            q["title"] = M.tr(f"q.{c.key}.collection.{ids[0]}", f"Collection : {titre}{num}", f"Collection: {en}{num}")
            q["tasks"] = [par_id[i]["tasks"][0] for i in ids]
            dons = [r for i in ids for r in par_id[i]["rewards"] if r["type"] == "item"]
            tirage = next((r for r in q["rewards"] if r["type"] == "random"), None)
            q["rewards"] = [dict(q["rewards"][0], xp=15 * len(ids))] + dons
            if tirage:  # moins de petits tirages, mais des tables partagees plus riches
                rare = f"butin_{c.voie}_rare"
                q["rewards"].append(dict(tirage))
                q["rewards"].append(dict(M.r_table(rare if rare in M.TABLES else "butin_equinoxe_rare"),
                                         id=M.qid(c.key, q["id"], "r", "collection")))
            q["shape"], q["size"] = "diamond", 1.1
            q["description"] = [M.T("&7Réunis toute la collection, dans l'ordre que tu veux. Chaque objet trouvé est retenu.",
                                    "&7Gather the whole collection, in any order. Each item you find is remembered.")]
            for i in ids[1:]:
                M.FUSION[i] = ids[0]
                l.remove(i)
                c.quests.remove(par_id[i])
                c.section_of.pop(i, None)
            n_avant += len(ids)
            n_apres += 1
    return n_avant, n_apres


def repare_liens(M, chaps):
    """Un lien suit la quete reunie dans une collection ; pas deux liens vers la meme quete dans un chapitre."""
    existe = {q["id"] for c in chaps for q in c.quests}
    n = 0
    for c in chaps:
        vus = set()
        for h, l in c.liens.items():
            bons = []
            for k in l:
                k["linked_quest"] = M.FUSION.get(k["linked_quest"], k["linked_quest"])
                if k["linked_quest"] in existe and k["linked_quest"] not in vus:
                    vus.add(k["linked_quest"])
                    bons.append(k)
            c.liens[h] = bons
            n += len(bons)
    return n


def separe(M, chaps, cle, n, neuve, *textes):
    """Deplace les sections n et suivantes d'un chapitre trop grand dans un nouveau chapitre (memes quetes, memes IDs)."""
    c = next(c for c in chaps if c.key == cle)
    d = M.chap(neuve, c.group, *textes)
    d.butin, d.choix, d.liens = c.butin, c.choix, {}
    d.sections, c.sections = c.sections[n:], c.sections[:n]
    partent = {i for i, s in c.section_of.items() if s >= n}
    d.quests = [q for q in c.quests if q["id"] in partent]
    c.quests = [q for q in c.quests if q["id"] not in partent]
    d.section_of = {i: c.section_of.pop(i) - n for i in partent}
    for nom in ("grids", "liens"):
        avant = getattr(c, nom)
        setattr(d, nom, {h: l for h, l in avant.items() if h in partent})
        setattr(c, nom, {h: l for h, l in avant.items() if h not in partent})
    chaps.insert(chaps.index(c) + 1, d)


# ------------------------------------------------------------------ 3. ligne principale et placement
PAS, MARGE = 2.1, 0.22


def _poids(q):
    return {1.25: 2.2, 1.5: 4.0, 2.0: 9.0}.get(q.get("size", 1.0), 1.0) * (0.3 if q.get("optional") else 1.0)


def principale(c, qs, grille):
    """Le chemin le plus important de la section, de son entree a son etape la plus haute."""
    ids = {q["id"]: q for q in qs}
    utile = {d for q in c.quests if q["id"] not in grille for d in q.get("dependencies", [])
             if d in ids and c.section_of[q["id"]] > c.section_of[d]}
    meilleur = {}

    def mieux(i):
        if i not in meilleur:
            meilleur[i] = (0.0, [])
            q = ids[i]
            p = _poids(q) + (2.0 if i in utile else 0.0) + 0.15 * len(c.grids.get(i, []))
            avant = [mieux(d) for d in q.get("dependencies", []) if d in ids]
            a = max(avant, key=lambda x: x[0], default=(0.0, []))
            meilleur[i] = (a[0] + p, a[1] + [i])
        return meilleur[i]

    return max((mieux(i) for i in ids), key=lambda x: x[0])[1]


class Place:
    """Tableau des places deja prises (centre, demi-largeur, demi-hauteur)."""
    def __init__(self):
        self.boites = []

    def libre(self, boites):
        return not any(abs(x - a) < w + u + MARGE and abs(y - b) < h + v + MARGE
                       for x, y, w, h in boites for a, b, u, v in self.boites)

    def prend(self, boites):
        self.boites += boites


def _arbre(c, racine, enfants, par_id, objets):
    """Positions relatives d'une branche secondaire : (id, x, y, demi-taille)."""
    out = []

    def pose(i, x, haut):
        t = par_id[i].get("size", 1.0)
        ks = enfants.get(i, [])
        y, centres = haut, []
        for k in ks:
            centre, y = pose(k, x + max(1.55, (t + par_id[k].get("size", 1.0)) / 2 + 0.35), y)
            centres.append(centre)
        bloc = objets.get(i, [])
        if bloc:
            cols = min(8, max(2, math.ceil(math.sqrt(len(bloc) * 2.2))))
            pas = max(q["size"] for q in bloc) + 0.18
            rangs = math.ceil(len(bloc) / cols)
            for n, q in enumerate(bloc):
                out.append((q["id"], x + max(1.45, t / 2 + pas / 2 + 0.2) + (n % cols) * pas, y + pas / 2 + (n // cols) * pas, q["size"] / 2))
            centres.append(y + rangs * pas / 2)
            y += rangs * pas + 0.15
        if not centres:
            out.append((i, x, haut + t / 2, t / 2))
            return haut + t / 2, haut + t + 0.3
        m = (min(centres) + max(centres)) / 2
        out.append((i, x, m, t / 2))
        return m, max(y, m + t / 2 + 0.3)

    pose(racine, 0.0, 0.0)
    y0 = next(y for i, _, y, _ in out if i == racine)
    return [(i, x, y - y0, t) for i, x, y, t in out]


def section(M, c, s, par_id, grille):
    """Place une section autour de sa ligne principale. Renvoie (positions, ligne principale) ou None."""
    qs = [q for q in c.quests if c.section_of[q["id"]] == s and q["id"] not in grille]
    if not qs:
        return None
    if c.manual:  # bestiaire : le dessin existe deja, seule la recompense finale se rapproche
        pos = {q["id"]: (q["x"], q["y"]) for q in qs}
        fin = max(qs, key=lambda q: q["x"])
        autres = [x for i, (x, _) in pos.items() if i != fin["id"]]
        if autres and fin.get("min_required_dependencies"):
            pos[fin["id"]] = (max(autres) + 2.2, pos[fin["id"]][1])
        return pos, []
    ids = {q["id"] for q in qs}
    objets = {h: [par_id[i] for i in c.grids.get(h, [])] + c.liens.get(h, []) for h in ids}
    if c.free:
        ligne = []
    else:
        ligne = principale(c, qs, grille)
    prof = {}

    def p(i):
        if i not in prof:
            prof[i] = 1 + max((p(d) for d in par_id[i].get("dependencies", []) if d in ids), default=-1)
        return prof[i]

    enfants, racines = {}, []
    for q in qs:
        if q["id"] in ligne:
            continue
        ds = [d for d in q.get("dependencies", []) if d in ids]
        (enfants.setdefault(max(ds, key=p), []).append(q["id"]) if ds else racines.append(q["id"]))
    pos, pris = {}, Place()
    x = 0.0
    for n, i in enumerate(ligne):
        q = par_id[i]
        q["size"] = max(1.35, round(q.get("size", 1.0) * 1.2, 2))
        if "shape" not in q or q["shape"] == "rsquare":
            q["shape"] = "circle"
        if n:
            x += PAS + max(0.0, (q["size"] + par_id[ligne[n - 1]]["size"]) / 2 - 1.35)
        pos[i] = (x, 0.0)
        pris.prend([(x, 0.0, q["size"] / 2 + 0.1, q["size"] / 2 + 0.1)])
    if ligne:  # la bande de la ligne principale reste libre
        pris.prend([(x / 2, 0.0, x / 2 + 0.6, 0.45)])
    for i in ligne:
        px, _ = pos[i]
        branches = [(k, _arbre(c, k, enfants, par_id, objets)) for k in enfants.get(i, [])]
        if objets.get(i):
            bloc = objets[i]
            cols = min(8, max(1, math.ceil(math.sqrt(len(bloc) * 1.6))))
            pas = max(q["size"] for q in bloc) + 0.18
            branches.append((None, [(q["id"], (n % cols) * pas, (n // cols) * pas, q["size"] / 2) for n, q in enumerate(bloc)]))
        for k, rel in sorted(branches, key=lambda b: -len(b[1])):
            bloc = k is None
            hauteur = max(r[2] for r in rel) - min(r[2] for r in rel)
            choix = None
            for dx in (0.0, 0.7, 1.05, 1.5, 2.1, 2.8, 3.5, 4.6, 6.0, 8.0, 10.0):
                for pasy in range(0, 60):
                    dy = 1.45 + pasy * 0.35
                    cout = dy + 0.75 * dx + (0.25 * hauteur if bloc else 0)
                    if choix and cout >= choix[0]:
                        break
                    for sens in (-1, 1):
                        oy = sens * dy - (hauteur if bloc and sens < 0 else 0.0)
                        b = [(px + dx + rx, oy + ry, t, t) for _, rx, ry, t in rel]
                        if min(abs(v[1]) - v[3] for v in b) < 0.75 or not pris.libre(b):
                            continue
                        cout2 = cout + (0.05 if sens < 0 else 0.0)
                        if not choix or cout2 < choix[0]:
                            choix = (cout2, dx, oy)
            if not choix:
                raise SystemExit(f"placement impossible dans {c.key}")
            _, dx, oy = choix
            for qi, rx, ry, t in rel:
                pos[qi] = (px + dx + rx, oy + ry)
            pris.prend([(px + dx + rx, oy + ry, t, t) for _, rx, ry, t in rel])
    if racines:  # quetes independantes (boss, bestiaire) : en blocs, sous la ligne
        bas = max((b[1] + b[3] for b in pris.boites), default=-1.0) + (1.3 if pris.boites else 1.0)
        cx, rang = 0.0, 0.0
        for r in racines:
            rel = _arbre(c, r, enfants, par_id, objets)
            g, d = min(v[1] - v[3] for v in rel), max(v[1] + v[3] for v in rel)
            h, b = min(v[2] - v[3] for v in rel), max(v[2] + v[3] for v in rel)
            if cx and cx + d - g > 15.0:
                bas, cx, rang = bas + rang + 0.35, 0.0, 0.0
            for qi, rx, ry, _ in rel:
                pos[qi] = (cx - g + rx, bas - h + ry)
            cx += d - g + 0.35
            rang = max(rang, b - h)
    return pos, ligne


def rangs(blocs):
    """Coupe la suite des sections en rangees de largeurs voisines, pour un chapitre plus large que haut."""
    larg = [b[4] + 1.2 for b in blocs]
    cible = max(max(larg), min(54.0, max(30.0, math.sqrt(sum(b[4] * b[5] for b in blocs) * 3.0))))
    n = max(1, math.ceil(sum(larg) / cible - 0.12))
    cout = {0: (0.0, [])}  # nombre de sections placees -> (ecart, coupes)
    for _ in range(n):
        suite = {}
        for debut, (total, coupes) in cout.items():
            for fin in range(debut + 1, len(larg) + 1):
                v = (total + sum(larg[debut:fin]) ** 2, coupes + [fin])
                if fin not in suite or v[0] < suite[fin][0]:
                    suite[fin] = v
        cout = suite
        if len(larg) in cout and _ == n - 1:
            break
    coupes = cout[len(larg)][1] if len(larg) in cout else [len(larg)]
    return [blocs[a:b] for a, b in zip([0] + coupes, coupes)]


def mise_en_page(M, c, images):
    """Place les sections dans des cadres, en rangees de meme hauteur, sous la banniere du chapitre."""
    par_id = {q["id"]: q for q in c.quests}
    for l in c.liens.values():
        par_id.update({q["id"]: q for q in l})
    grille = {g for l in c.grids.values() for g in l}
    demi = lambda i: par_id[i].get("size", 1.0) / 2
    for l in c.grids.values():
        for i in l:
            par_id[i]["hide_until_deps_complete"] = True  # apparait quand sa quete centrale est faite
    blocs = []
    for s, nom in enumerate(c.sections):
        r = section(M, c, s, par_id, grille)
        if r:
            pos, ligne = r
            g, d = min(x - demi(i) for i, (x, _) in pos.items()), max(x + demi(i) for i, (x, _) in pos.items())
            h, b = min(y - demi(i) for i, (_, y) in pos.items()), max(y + demi(i) for i, (_, y) in pos.items())
            plaque = images.plaque(c, s) if nom else None
            larg = max(d - g, plaque[1] if plaque else 0) + 2.0
            blocs.append([s, pos, ligne, (g, d, h, b), larg, b - h + (3.3 if plaque else 1.8), plaque])
    if not c.free and not c.manual:
        visibles = {d for q in c.quests if not q.get("optional") for d in q.get("dependencies", [])} | {i for b in blocs for i in b[2]}
        for q in c.quests:  # une quete facultative hors de la ligne principale n'apparait qu'une fois a portee
            if q.get("optional") and q.get("dependencies") and q["id"] not in visibles:
                q["hide_until_deps_complete"] = True
    rangees = rangs(blocs)
    largeur = max(16.0, max(sum(b[4] + 1.2 for b in r) - 1.2 for r in rangees))
    y = 0.0
    c.images = []
    ecart = 1.2
    precedent = None
    for r in rangees:
        haut = max(b[5] for b in r)
        plus = (largeur - sum(b[4] for b in r) - ecart * (len(r) - 1)) / len(r)
        x = -largeur / 2
        for b in r:
            s, pos, ligne, (g, d, h, bas), larg, _, plaque = b
            L = larg + plus
            images.cadre(c, x, y, L, haut)
            tete = 2.3 if plaque else 0.9
            if plaque:
                images.pose(c, plaque[0], x + 0.55 + plaque[1] / 2, y + 1.2, plaque[1], 1.7, 3, survol=c.sections[s])
            ox = x + L / 2 - (g + d) / 2
            oy = y + tete + (haut - tete - 0.9) / 2 - (h + bas) / 2 + 0.1
            for i, (px, py) in pos.items():
                par_id[i]["x"], par_id[i]["y"] = round(ox + px, 3), round(oy + py, 3)
            if len(ligne) > 1:
                a, z = par_id[ligne[0]], par_id[ligne[-1]]
                images.chemin(c, a["x"], z["x"], a["y"])
            if precedent is not None and not c.manual and not c.free:  # fleche vers la section suivante
                if precedent == y:
                    images.pose(c, "fleche", x - ecart / 2, y + haut / 2, 1.0, 1.0, 4)
                else:
                    images.pose(c, "fleche", 0.0, y - 0.7, 1.0, 1.0, 4, tourne=90.0)
            precedent = y
            x += L + ecart
        y += haut + 1.4
    images.banniere(c, 0.0, largeur, y - 1.4)
    return [b[2] for b in blocs]


# ------------------------------------------------------------------ 5. guide et recompenses utiles
TROP_CHER = re.compile(r"netherite|nether_star|dragon|elytra|totem|beacon|creative|ultimate|supreme|spawner|singularity|"
                       r"terrasteel|gaia|antimatter|_block$|diamond|heart|star$|shulker|infused_breath|rune_|cosmilite|daemonium")


PRINCIPALES = set()  # objets demandes par les lignes principales (pour choisir les recettes utiles)


def recettes():
    f = Path(__file__).with_name("quetes_recettes.json")
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def guide(M, c, lignes, R, suivantes, theme):
    """Aide des etapes principales : fabrication, etape suivante, et ingredients offerts pour celle-ci."""
    par_id = {q["id"]: q for q in c.quests}
    aides = 0
    PRINCIPALES.update(o for i in suivantes for o in _objets(par_id[i])[:2])
    entrees = {l[0] for l in lignes if l}
    for i, suite in suivantes.items():
        q, n = par_id[i], par_id.get(suite)
        d = q.setdefault("description", [])
        if i in entrees:  # une illustration ouvre chaque section
            d.insert(0, f"{{image:{M.NS}:textures/quests/chapitres/vignette_{theme}.png width:200 height:50 align:center}}")
            d.insert(1, "")
        elif q["tasks"][0]["type"] == "item" and len(q["tasks"]) == 1 and _objets(q):
            d.insert(0, f"{{image:item:{_objets(q)[0]} width:32 height:32 align:center}}")
            d.insert(1, "")
        if suite is None and not any(r["type"] == "choice" for r in q["rewards"]):  # fin du chapitre : un cadeau au choix
            q["rewards"].append(dict(M.r_choix(f"choix_{c.voie}"), id=M.qid(c.key, i, "r", "fin")))
        plusieurs = len(q["tasks"]) > 1
        for o in _objets(q)[:2]:
            rec = R.get(o)
            if rec and len(rec["i"]) <= 6:
                if d and d[-1] != "":
                    d.append("")
                txt = (f"&6{{{rec['k']}}} :&r " if plusieurs else M.T("&6Pour le fabriquer :&r", "&6To craft it:&r") + " ") + ", ".join(
                    f"{nb} × {{{v[0]}}}" + (" " + M.T("&7(ou semblable)&r", "&7(or similar)&r") if len(v) > 1 else "")
                    for _, nb, *v in rec["i"])
                if rec.get("m"):
                    txt += " " + M.T("&7(avec :", "&7(using:") + f" {{{rec['m']}}})&r"
                d.append(txt)
        if n:
            if d:
                d.append("")
            d.append(M.T("&bEnsuite :&r", "&bNext:&r") + " " + n["title"])
            dons = []
            deja = set(_objets(q)) | set(_objets(n))
            for o in _objets(n)[:1]:
                for ing, nb, *_ in (R.get(o) or {"i": []})["i"]:
                    if ing not in deja and not TROP_CHER.search(ing) and ing in M.CONNUS and len(dons) < 2:
                        dons.append((ing, min(8, max(1, nb))))
            if dons:
                q["rewards"] = [r for r in q["rewards"] if not (r["type"] == "random" and q.get("size", 1) < 1.5)]
                q["rewards"] += [dict(M.r_item(*x), id=M.qid(c.key, i, "r", f"suite{k}")) for k, x in enumerate(dons)]
                aides += 1
    return aides


def ordre(c, lignes):
    """Ligne principale de tout le chapitre, section apres section : {quete: quete suivante}."""
    tout = [i for l in lignes for i in l]
    return {a: b for a, b in zip(tout, tout[1:] + [None])}
