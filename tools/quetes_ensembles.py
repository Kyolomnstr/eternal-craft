"""Regroupe, dans les grilles, les pieces d'un meme ensemble en une seule quete (0.10.1, demande du proprietaire) :
une quete par armure complete, une quete par lot d'outils (pioche, hache, pelle, houe). Les epees et les autres armes
restent des quetes separees, comme les collections.

La quete regroupee garde l'ID de la premiere quete du lot, et chaque tache garde l'ID qu'elle avait dans sa quete
d'origine : les pieces deja validees par un joueur le restent."""
import re

ARMURE = "helmet|hat|hood|goggles|cloak|chestplate|robes|robe|leggings|boots"
OUTIL = "pickaxe|pick|axe|shovel|hoe"

# base (sans mod ni nom de piece) -> (francais, anglais), precedes de « Armure » ou « Outils »
MATIERES = {
    "leather": ("en cuir", "Leather"), "chainmail": ("de mailles", "Chainmail"), "iron": ("en fer", "Iron"),
    "golden": ("en or", "Golden"), "diamond": ("en diamant", "Diamond"), "netherite": ("en Netherite", "Netherite"),
    "wooden": ("en bois", "Wooden"), "stone": ("en pierre", "Stone"), "fur": ("en fourrure", "Fur"),
    "cardboard": ("en carton", "Cardboard"), "gingerbread": ("en pain d'épices", "Gingerbread"),
    "bronze": ("en bronze", "Bronze"), "osmium": ("en osmium", "Osmium"), "armor_steel": ("en acier", "Steel"),
    "compressed_iron": ("en fer compressé", "Compressed Iron"), "sterling": ("en argent sterling", "Sterling"),
    "diving": ("de plongée", "Diving"), "ironwood": ("en bois de fer", "Ironwood"),
    "steeleaf": ("en feuille d'acier", "Steeleaf"), "arctic": ("arctique", "Arctic"), "yeti": ("de yéti", "Yeti"),
    "zanite": ("en zanite", "Zanite"), "skyjade": ("en jade céleste", "Skyjade"), "stratus": ("en stratus", "Stratus"),
    "cloggrum": ("en cloggrum", "Cloggrum"), "froststeel": ("en acier de givre", "Froststeel"),
    "utherium": ("en uthérium", "Utherium"), "forgotten": ("du métal oublié", "Forgotten"),
    "manasteel": ("en manacier", "Manasteel"), "manaweave": ("en manasoie", "Manaweave"),
    "refined_glowstone": ("en pierre lumineuse raffinée", "Refined Glowstone"),
    "refined_obsidian": ("en obsidienne raffinée", "Refined Obsidian"), "pneumatic": ("pneumatique", "Pneumatic"),
    "armor_faraday": ("de Faraday", "Faraday"), "neptunium": ("en neptunium", "Neptunium"),
    "terrible": ("de la Terreur", "Terrible"), "fiery": ("ardente", "Fiery"),
    "knightmetal": ("en métal de chevalier", "Knightmetal"), "gravitite": ("en gravitite", "Gravitite"),
    "obsidian": ("en obsidienne", "Obsidian"), "neptune": ("de Neptune", "Neptune"), "phoenix": ("du Phénix", "Phoenix"),
    "valkyrie": ("de valkyrie", "Valkyrie"), "stormforged": ("forgée par l'orage", "Stormforged"),
    "resonarium": ("en résonarium", "Resonarium"), "warden": ("du Warden", "Warden"),
    "adamantite": ("en adamantite", "Adamantite"), "terrasteel": ("en terracier", "Terrasteel"),
    "elementium": ("en élémentium", "Elementium"), "soul_stained_steel": ("en acier d'âme", "Soul-Stained Steel"),
    "malignant_stronghold": ("de la forteresse maligne", "Malignant Stronghold"), "tyr": ("de Tyr", "Tyr"),
    "mortem": ("de Mortem", "Mortem"), "draco_arcanus": ("du Draco Arcanus", "Draco Arcanus"),
    "remnant": ("des damnés", "Remnant"), "griefer": ("de griefer", "Griefer"),
    "soul_hunter": ("du chasseur d'âmes", "Soul Hunter"), "ruby": ("en rubis", "Ruby"),
    "sapphire": ("en saphir", "Sapphire"), "topaz": ("en topaze", "Topaz"), "iridium": ("en iridium", "Iridium"),
    "onyx": ("en onyx", "Onyx"), "dimlite": ("en dimlite", "Dimlite"), "conductite": ("en conductite", "Conductite"),
    "cosmilite": ("en cosmilite", "Cosmilite"), "hellspec": ("en hellspec", "Hellspec"),
    "nyxium_knight": ("du chevalier de nyxium", "Nyxium Knight"), "nyxium": ("en nyxium", "Nyxium"),
    "reverium_paladin": ("du paladin de révérium", "Reverium Paladin"), "reverium": ("en révérium", "Reverium"),
    "virentium": ("en virentium", "Virentium"), "void_mage": ("du mage du vide", "Void Mage"),
    "void": ("du vide", "Void"), "exodium_warlock": ("du sorcier d'exodium", "Exodium Warlock"),
    "exodium": ("en exodium", "Exodium"), "conjuror": ("du conjurateur", "Conjuror"),
    "evil_king": ("du roi maléfique", "Evil King"), "necronium": ("en nécronium", "Necronium"),
    "skyroot": ("en racine céleste", "Skyroot"), "holystone": ("en pierre sacrée", "Holystone"),
    "lead": ("en plomb", "Lead"), "silver": ("en argent", "Silver"),
    "certus_quartz": ("en quartz certus", "Certus Quartz"), "nether_quartz": ("en quartz du Nether", "Nether Quartz"),
    "fluix": ("en fluix", "Fluix"), "dawnstone": ("en pierre d'aube", "Dawnstone"), "flesh": ("de chair", "Flesh"),
    "osseous": ("en os", "Osseous"), "reinforced_deorum": ("en deorum renforcé", "Reinforced Deorum"),
    "sinful": ("du pécheur", "Sinful"), "ancient": ("ancienne", "Ancient"),
    "battlemage": ("du mage de bataille", "Battlemage"), "witch": ("de sorcière", "Witch"),
    "aqua": ("du mage de l'eau", "Aquamancer"), "air": ("du mage de l'air", "Aethermancer"),
    "earth": ("du mage de la terre", "Geomancer"),
}
# Ensembles aux noms irreguliers, ou dont une piece est demandee ailleurs (elle est alors ajoutee au lot).
SPECIAUX = [
    ("minecolonies:pirate_hat pirate_top pirate_leggins pirate_boots", "La tenue du capitaine pirate", "Pirate Captain Outfit"),
    ("minecolonies:pirate_cap pirate_chest pirate_legs pirate_shoes", "La tenue du matelot pirate", "Pirate Sailor Outfit"),
    ("alexscaves:primordial_helmet primordial_tunic primordial_pants", "Armure primordiale", "Primordial Armor"),
    ("deeperdarker:warden_helmet warden_chestplate warden_leggings warden_boots", "Armure du Warden", "Warden Armor"),
    ("aquamirae:three_bolt_helmet three_bolt_suit three_bolt_leggings three_bolt_boots", "Le scaphandre à trois boulons", "Three-Bolt Diving Suit"),
    ("aquamirae:abyssal_heaume abyssal_brigantine abyssal_leggings abyssal_boots", "Armure de l'abysse aveuglant", "Armor of the Blinding Abyss"),
    ("candlelight:cooking_hat chefs_jacket chefs_pants chefs_boots", "La tenue du chef", "The Chef's Outfit"),
    ("brewery:brewfest_hat brewfest_regalia brewfest_trousers brewfest_boots", "Costume de fête de la bière", "Brewfest Costume"),
    ("brewery:brewfest_hat_red brewfest_blouse brewfest_dress brewfest_shoes", "Robe de fête de la bière", "Brewfest Dress"),
    ("ars_nouveau:arcanist_hood arcanist_robes arcanist_leggings arcanist_boots", "Tenue de l'arcaniste", "Arcanist Outfit"),
    ("ars_nouveau:sorcerer_hood sorcerer_robes sorcerer_leggings sorcerer_boots", "Tenue de l'ensorceleur", "Sorcerer Outfit"),
    ("ars_elemental:fire_hat fire_robes fire_leggings fire_boots", "Armure du mage du feu", "Pyromancer Armor"),
    ("embers:ashen_goggles ashen_cloak ashen_leggings ashen_boots", "Tenue de cendre", "Ashen Outfit"),
    ("undergarden:ancient_helmet ancient_chestplate ancient_leggings", "Armure ancienne", "Ancient Armor"),
]
ADJECTIFS = {"ardente": "ardents"}  # accord avec « outils »


def _liste(txt):
    ns, _, reste = txt.partition(":")
    return [f"{ns}:{x}" for x in reste.split()]


def _objet(q):
    """L'objet d'un petit carre (une seule tache, sans NBT), sinon None."""
    t = q["tasks"]
    return t[0]["item"] if len(t) == 1 and t[0]["type"] == "item" and isinstance(t[0]["item"], str) else None


def _titre(genre, base):
    nom = re.sub("_armor$", "", base.split(":", 1)[1])
    fr, en = MATIERES[nom]
    return (f"Armure {fr}", f"{en} Armor") if genre == "armure" else (f"Outils {ADJECTIFS.get(fr, fr)}", f"{en} Tools")


def regroupe(M, c):
    """Fusionne les ensembles des grilles du chapitre. Renvoie [(titre, ID gardee, IDs retirees)]."""
    par_id = {q["id"]: q for q in c.quests}
    fusions, remplace = [], {}
    for hub, carres in c.grids.items():
        lots = {}
        for i in carres:
            obj = _objet(par_id[i])
            if not obj:
                continue
            sp = next((s for s in SPECIAUX if obj in _liste(s[0])), None)
            if sp:
                lots.setdefault(("special", sp[0]), []).append(i)
                continue
            for genre, mots in (("armure", ARMURE), ("outils", OUTIL)):
                m = re.fullmatch(rf"(.+?)_(?:scouter_)?(?:{mots})", obj)
                if m:
                    lots.setdefault((genre, re.sub("_armor$", "", m[1])), []).append(i)
                    break
        for (genre, base), ids in lots.items():
            if len(ids) < 2 or (genre != "special" and re.sub("_armor$", "", base.split(":", 1)[1]) not in MATIERES):
                continue
            q = par_id[ids[0]]
            if genre == "special":
                _, fr, en = next(s for s in SPECIAUX if s[0] == base)
                la = {_objet(par_id[i]): par_id[i]["tasks"][0] for i in ids}
                taches = [la.get(o) or dict(M.t_item(o), id=M.qid(c.key, "ensemble", o)) for o in _liste(base)]
            else:
                fr, en = _titre(genre, base)
                taches = [par_id[i]["tasks"][0] for i in ids]
            n = len(taches)
            tirage = next((r for r in q["rewards"] if r["type"] == "random"), None)
            q["title"] = M.tr(f"q.{c.key}.ensemble.{base.replace(':', '.').split(' ')[0]}.{genre}", fr, en)
            q["tasks"] = taches
            q["rewards"] = [dict(q["rewards"][0], xp=10 * n)] + [r for r in q["rewards"][1:] if r["type"] != "random"]
            if tirage:  # un tirage par piece (les IDs d'origine), plus un tirage de bonus
                q["rewards"] += [r for i in ids for r in par_id[i]["rewards"] if r["type"] == "random"]
                q["rewards"].append(dict(tirage, id=M.qid(c.key, q["id"], "r", "ensemble")))
            q["size"] = 1.0
            for i in ids[1:]:
                remplace[i] = ids[0]
            fusions.append((fr, en, [t["item"] for t in taches], ids))
        carres[:] = [i for i in carres if i not in remplace]
    c.quests[:] = [q for q in c.quests if q["id"] not in remplace]
    for q in c.quests:
        if "dependencies" in q:
            q["dependencies"] = [d for d in dict.fromkeys(remplace.get(d, d) for d in q["dependencies"]) if d != q["id"]]
    for i in remplace:
        c.section_of.pop(i, None)
    return fusions
