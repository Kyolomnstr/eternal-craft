"""Ordre de progression (0.11.1), applique par refonte() autour de la mise en page.

avant() : sections deplacees ou reordonnees, et chaines de boss (les IDs ne changent pas, seules les
          dependances et les places bougent).
apres() : les chapitres de pure collection n'ont plus de quete facultative. FTB Quests compte un chapitre
          comme termine quand toutes ses quetes obligatoires le sont : un chapitre sans quete obligatoire
          parait donc fini des la premiere quete faite."""

# Chapitres de pure collection : le chapitre n'est fini que quand tout est reuni.
COLLECTION = {"armurerie", "arsenal", "herbier", "potager", "arboretum", "rucher", "aquarium", "grande_table",
              "discotheque", "trophees", "delices", "best_nuit", "best_animaux", "best_alex", "best_eaux",
              "best_cavernes", "best_nether_end", "best_crepuscule", "best_ciel", "best_profondeurs",
              "best_pillards", "best_legendes"}

# Terramity (guide du mod) : Gob, puis le gardien des epreuves, puis Merlin et Circe, et Gundalf en dernier.
# Les renifleurs (super puis ultra) sont un defi facultatif apres Gundalf.
TERRAMITY_INVOCATIONS = ("gob", "roi_gnome", "gardien", "gundalf", "super_renifleur", "ultra_renifleur")

# Chapitre des boss, section de Terramity : (quete, dependances)
BOSS_TERRAMITY = (
    ("t_colosses", ()), ("t_uvogre", ()), ("t_hellrok", ("t_colosses",)),
    ("t_gob", ()), ("t_gardien", ("t_gob",)), ("t_gatmancer", ("t_gardien",)), ("t_virtue", ("t_gardien",)),
    ("t_merlin", ("t_gardien",)), ("t_circe", ("t_gardien",)), ("t_gundalf", ("t_merlin", "t_circe")),
    ("t_super", ("t_gundalf",)), ("t_ultra", ("t_super",)),
)


# Un ingredient doit etre appris avant la quete qui s'en sert : (chapitre, quete, quete qui doit passer avant).
# La quete d'avant prend les dependances de la quete, et la quete depend d'elle.
AVANT = (
    ("crepuscule", "lingot_feu", "larmes_feu"),  # le lingot ardent demande des larmes ardentes
    ("usines", "moteur", "fils"),  # moteur et alternateur demandent des bobines de cuivre
    ("airs", "gaz", "conduits"),  # chauffage a gaz et bruleur demandent des conduits
    ("energie", "livre_powah", "pate"),  # le livre de Powah demande de la pate dielectrique
    ("integrated", "tunnels", "interface"),  # importeurs et exportateurs demandent une interface
    ("ars_nouveau", "elemental", "focus"),  # le focus du feu demande le petit focus
    ("malum", "faux", "pierre_ame"),  # la faux demande de la pierre d'ame traitee
)


def _chap(chaps, cle):
    return next(c for c in chaps if c.key == cle)


def reordonne(c, ordre):
    """Change l'ordre des sections d'un chapitre : ordre = anciens numeros dans le nouvel ordre."""
    neuf = {a: n for n, a in enumerate(ordre)}
    c.sections = [c.sections[a] for a in ordre]
    c.section_of = {i: neuf[s] for i, s in c.section_of.items()}


def deplace(M, c, cles, s):
    """Met des quetes (et leurs collections) dans la section s."""
    for k in cles:
        i = M.qid(c.key, k)
        if i not in c.section_of:
            raise SystemExit(f"ordre : quete inconnue {c.key}/{k}")
        c.section_of[i] = s
        for g in c.grids.get(i, []):
            c.section_of[g] = s


def avant(M, chaps):
    t = _chap(chaps, "terramity")
    noms = [M.LANG["fr_fr"][s.strip("{}")] for s in t.sections]
    inv = next(n for n, s in enumerate(noms) if "invocations" in s)
    met = next(n for n, s in enumerate(noms) if "taux légendaires" in s)
    ordre = list(range(len(t.sections)))
    ordre.remove(inv)
    ordre.insert(ordre.index(met), inv)  # les invocations avant les metaux legendaires
    reordonne(t, ordre)
    deplace(M, t, TERRAMITY_INVOCATIONS, ordre.index(inv))
    deplace(M, t, ("i_vertu",), ordre.index(met))  # la Vertu demande l'alliage hellspec
    for cle, q, k in AVANT:
        c = _chap(chaps, cle)
        par_id = {x["id"]: x for x in c.quests}
        qq, kk = par_id[M.qid(cle, q)], par_id[M.qid(cle, k)]
        kk["dependencies"] = [d for d in qq.get("dependencies", []) if d != kk["id"]]
        if not kk["dependencies"]:
            del kk["dependencies"]
        qq["dependencies"] = [d for d in qq.get("dependencies", []) if d != kk["id"]] + [kk["id"]]
        if c.section_of[kk["id"]] > c.section_of[qq["id"]]:
            deplace(M, c, (k,), c.section_of[qq["id"]])
    b = _chap(chaps, "boss")
    par_id = {q["id"]: q for q in b.quests}
    suite = []
    for k, deps in BOSS_TERRAMITY:
        q = par_id[M.qid("boss", k)]
        if deps:
            q["dependencies"] = [M.qid("boss", d) for d in deps]
        suite.append(q)
    reste = [q for q in b.quests if q not in suite]
    debut = b.quests.index(min(suite, key=b.quests.index))
    b.quests = reste[:debut] + suite + reste[debut:]


def apres(M, chaps):
    n = 0
    for c in chaps:
        if c.key in COLLECTION:
            for q in c.quests:
                if q.pop("optional", None):
                    n += 1
    return n
