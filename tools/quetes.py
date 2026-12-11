"""Genere les quetes FTB Quests d'Eternal Craft (format SNBT de FTB Quests 2001.x, Minecraft 1.20.1).

Usage (depuis la racine de l'instance Prism) :
    python tools/quetes.py <dossier de sortie> [ids.txt [ents.txt]]

Le dossier de sortie recoit data.snbt, chapter_groups.snbt, chapters/ et reward_tables/ :
c'est le contenu de minecraft/config/ftbquests/quests. Avec ids.txt (un ID d'objet par ligne,
extrait des jars du pack) et ents.txt (entites et dimensions), chaque objet, entite et dimension
utilise est verifie et le script s'arrete s'il en manque un.

Bilingue : FTB Quests 2001 (1.20.1) n'a pas de fichiers de langue a lui, mais un texte ecrit {cle}
est traduit par le jeu (I18n), dans la langue du joueur. Tous les textes sont donc des cles
eternalcraft ; les traductions sont ecrites dans minecraft/kubejs/assets/eternalcraft/lang/
(fr_fr.json et en_us.json), que KubeJS charge comme un pack de ressources cote client.
Une langue autre que le francais retombe sur l'anglais (comportement normal de Minecraft).

Theme : l'equinoxe. Voie du Soleil (technologie, orange), Voie de la Lune (magie, bleu),
chapitres communs de l'Equinoxe. Les IDs FTB Quests sont stables : derives du nom de chaque element.
Le contenu des chapitres est dans quetes_equinoxe.py, quetes_soleil.py et quetes_lune.py.
"""

from __future__ import annotations

import hashlib
import json
import math
import shutil
import sys
from pathlib import Path

SOL, LUNE, EQ = "&6", "&9", "&e"  # orange = soleil, bleu = lune, or pale = equinoxe
COLOR = {"equinoxe": EQ, "soleil": SOL, "lune": LUNE}
USED_ITEMS: set[str] = set()
ENTITIES: set[str] = set()
DIMS: set[str] = set()
TAGS: set[str] = set()
LANG: dict[str, dict[str, str]] = {"fr_fr": {}, "en_us": {}}
NS = "eternalcraft"


def qid(*key: str) -> str:
    """ID FTB Quests stable (16 chiffres hexa, jamais 0 en tete pour rester un long positif)."""
    h = hashlib.sha1("/".join(key).encode()).hexdigest()[:16].upper()
    return ("1" + h[1:]) if h[0] in "089ABCDEF" else h


def as_long(hex_id: str) -> str:
    return f"{int(hex_id, 16)}L"


# ------------------------------------------------------------------ traductions
def tr(key: str, fr: str, en: str) -> str:
    """Enregistre une traduction et renvoie le texte FTB qui l'affiche : {eternalcraft.cle}."""
    if not fr or not en:
        raise SystemExit(f"traduction manquante pour {key} : {fr!r} / {en!r}")
    k = f"{NS}.{key}"
    for lang, txt in (("fr_fr", fr), ("en_us", en)):
        old = LANG[lang].get(k)
        if old is not None and old != txt:
            raise SystemExit(f"cle de traduction en double avec deux textes : {k}\n  {old!r}\n  {txt!r}")
        LANG[lang][k] = txt
    return "{" + k + "}"


def T(fr: str, en: str) -> str:
    """Petit texte reutilisable (cases a cocher, titres de taches) : cle derivee du texte francais."""
    return tr("txt." + hashlib.sha1(fr.encode()).hexdigest()[:10], fr, en)


# ------------------------------------------------------------------ ecriture SNBT
class Raw:
    def __init__(self, s: str):
        self.s = s


def snbt(v, ind: int = 0) -> str:
    pad, pad1 = "\t" * ind, "\t" * (ind + 1)
    if isinstance(v, Raw):
        return v.s
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return f"{v}d"
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        if not v:
            return "[ ]"
        return "[\n" + "\n".join(pad1 + snbt(x, ind + 1) for x in v) + "\n" + pad + "]"
    if isinstance(v, dict):
        return "{\n" + "\n".join(f"{pad1}{k}: {snbt(x, ind + 1)}" for k, x in sorted(v.items())) + "\n" + pad + "}"
    raise TypeError(v)


def check_format(v, where: str = "") -> list[str]:
    """Reproduit les regles du lecteur de texte de FTB Library : un & doit etre suivi d'un code
    (0-9, a-f, k-o, r, #) ou ecrit \\& ; pas d'accolade isolee (substitution {cle})."""
    errs: list[str] = []
    if isinstance(v, dict):
        for k, x in v.items():
            errs += check_format(x, f"{where}/{k}")
    elif isinstance(v, list):
        for n, x in enumerate(v):
            errs += check_format(x, f"{where}[{n}]")
    elif isinstance(v, str):
        i, depth = 0, 0
        while i < len(v):
            ch = v[i]
            if ch == "\\":
                i += 2
                continue
            if ch == "&":
                nxt = v[i + 1] if i + 1 < len(v) else ""
                if not nxt or nxt.lower() not in "0123456789abcdefklmnor#":
                    errs.append(f"{where}: & invalide dans {v!r}")
            elif ch == "{":
                depth += 1
                if depth > 1:
                    errs.append(f"{where}: accolades imbriquees dans {v!r}")
            elif ch == "}":
                depth -= 1
                if depth < 0:
                    errs.append(f"{where}: accolade fermante isolee dans {v!r}")
            i += 1
        if depth > 0:
            errs.append(f"{where}: accolade non fermee dans {v!r}")
    return errs


def L(n: int) -> Raw:
    return Raw(f"{n}L")


def item(i: str) -> str:
    USED_ITEMS.add(i)
    return i


def tag_filter(tag: str) -> dict:
    """Accepte n'importe quel objet d'un tag (mod Item Filters)."""
    TAGS.add(tag)
    return {"Count": Raw("1b"), "id": "itemfilters:tag", "tag": {"value": tag}}


# ------------------------------------------------------------------ taches et recompenses
def t_item(i: str, n: int = 1) -> dict:
    d = {"type": "item", "item": item(i)}
    if n > 1:
        d["count"] = L(n)
    return d


def t_tag(tag: str, n: int, icon: str, fr: str, en: str) -> dict:
    d = {"type": "item", "item": tag_filter(tag), "icon": item(icon), "title": T(fr, en)}
    if n > 1:
        d["count"] = L(n)
    return d


def t_check(fr: str = "C'est fait", en: str = "Done") -> dict:
    return {"type": "checkmark", "title": T(fr, en)}


def kill(entity: str, n: int = 1, icon: str | None = None) -> dict:
    ENTITIES.add(entity)
    d = {"type": "kill", "entity": entity, "value": L(n)}
    if icon:
        d["icon"] = item(icon)
    return d


def t_dim(dim: str, icon: str | None = None) -> dict:
    """Aller dans une dimension."""
    DIMS.add(dim)
    d = {"type": "dimension", "dimension": dim}
    if icon:
        d["icon"] = item(icon)
    return d


def r_item(i: str, n: int = 1) -> dict:
    d = {"type": "item", "item": item(i)}
    if n > 1:
        d["count"] = n
    return d


def r_xp(n: int) -> dict:
    return {"type": "xp", "xp": n}


def r_table(name: str) -> dict:
    return {"type": "random", "table_id": Raw(as_long(TABLES[name]["id"]))}


# ------------------------------------------------------------------ tables de butin (facon ATM)
TABLES: dict[str, dict] = {}


def table(key: str, fr: str, en: str, icon: str, color: int, entries: list[tuple[str, int, float]]):
    TABLES[key] = {
        "id": qid("table", key),
        "title": tr(f"table.{key}", fr, en),
        "icon": item(icon),
        "loot_size": 1,
        "loot_crate": {
            "color": color,
            "drops": {"boss": 0, "monster": 0, "passive": 0},
            "string_id": key,
        },
        "rewards": [
            ({"item": item(i), "count": n, "weight": Raw(f"{w}f")} if n > 1 else {"item": item(i), "weight": Raw(f"{w}f")})
            for i, n, w in entries
        ],
    }


table("butin_equinoxe", f"{EQ}Butin de l'Équinoxe", f"{EQ}Equinox Loot", "minecraft:chest", 0xE8C872, [
    ("minecraft:bread", 16, 10.0), ("minecraft:torch", 32, 10.0), ("minecraft:iron_ingot", 8, 8.0),
    ("minecraft:gold_ingot", 6, 6.0), ("minecraft:copper_ingot", 16, 8.0), ("minecraft:coal", 24, 8.0),
    ("minecraft:lapis_lazuli", 12, 5.0), ("minecraft:redstone", 16, 5.0), ("minecraft:ender_pearl", 2, 3.0),
    ("minecraft:diamond", 2, 1.5), ("minecraft:name_tag", 1, 2.0), ("minecraft:saddle", 1, 2.0),
])
table("butin_soleil", f"{SOL}Butin du Soleil", f"{SOL}Sun Loot", "create:cogwheel", 0xF28C28, [
    ("create:andesite_alloy", 16, 10.0), ("create:cogwheel", 8, 8.0), ("create:shaft", 16, 8.0),
    ("create:zinc_ingot", 8, 8.0), ("minecraft:copper_ingot", 16, 8.0), ("minecraft:iron_ingot", 12, 8.0),
    ("create:brass_ingot", 6, 5.0), ("create:belt_connector", 8, 5.0), ("create:andesite_casing", 8, 5.0),
    ("create:precision_mechanism", 1, 1.5), ("create:electron_tube", 4, 2.0),
])
table("butin_lune", f"{LUNE}Butin de la Lune", f"{LUNE}Moon Loot", "minecraft:amethyst_shard", 0x3B6FD8, [
    ("minecraft:amethyst_shard", 16, 10.0), ("minecraft:lapis_lazuli", 16, 10.0), ("minecraft:glowstone_dust", 16, 8.0),
    ("minecraft:ender_pearl", 4, 6.0), ("minecraft:experience_bottle", 8, 6.0), ("minecraft:blaze_powder", 4, 5.0),
    ("minecraft:ghast_tear", 2, 2.0), ("minecraft:diamond", 2, 1.5), ("minecraft:nether_wart", 8, 6.0),
])
# Paliers de rarete (comme les tables commun -> mythique d'ATM, avec nos propres listes) :
# commun (ci-dessus) -> rare -> epique, une serie par voie, puis le Tresor de l'Eternite, commun aux trois.
table("butin_equinoxe_rare", f"{EQ}Butin rare de l'Équinoxe", f"{EQ}Rare Equinox Loot", "minecraft:barrel", 0xE8C872, [
    ("minecraft:diamond", 3, 8.0), ("minecraft:emerald", 8, 8.0), ("minecraft:golden_apple", 2, 8.0),
    ("minecraft:ender_pearl", 8, 8.0), ("minecraft:experience_bottle", 16, 8.0), ("minecraft:name_tag", 2, 6.0),
    ("minecraft:saddle", 1, 5.0), ("waystones:warp_stone", 1, 4.0),
    ("minecraft:obsidian", 16, 6.0), ("minecraft:blaze_rod", 6, 6.0),
])
table("butin_equinoxe_epique", f"{EQ}Trésor épique de l'Équinoxe", f"{EQ}Epic Equinox Treasure", "minecraft:ender_chest", 0xE8C872, [
    ("minecraft:netherite_scrap", 2, 8.0), ("minecraft:totem_of_undying", 1, 6.0), ("minecraft:enchanted_golden_apple", 1, 4.0),
    ("minecraft:diamond_block", 1, 6.0), ("minecraft:music_disc_pigstep", 1, 4.0), ("minecraft:heart_of_the_sea", 1, 4.0),
    ("minecraft:shulker_shell", 4, 6.0), ("minecraft:trident", 1, 3.0), ("minecraft:emerald_block", 2, 6.0),
])
table("butin_soleil_rare", f"{SOL}Butin rare du Soleil", f"{SOL}Rare Sun Loot", "create:precision_mechanism", 0xF28C28, [
    ("create:precision_mechanism", 2, 8.0), ("create:blaze_burner", 1, 6.0), ("create:brass_casing", 16, 8.0),
    ("mekanism:basic_control_circuit", 4, 8.0), ("mekanism:steel_casing", 1, 6.0), ("mekanism:ingot_osmium", 16, 8.0),
    ("ae2:fluix_crystal", 16, 8.0), ("ae2:certus_quartz_crystal", 16, 8.0), ("immersiveengineering:ingot_steel", 12, 8.0),
    ("pneumaticcraft:ingot_iron_compressed", 12, 8.0), ("ad_astra:steel_ingot", 8, 6.0),
])
table("butin_soleil_epique", f"{SOL}Trésor épique du Soleil", f"{SOL}Epic Sun Treasure", "mekanism:elite_control_circuit", 0xF28C28, [
    ("mekanism:advanced_control_circuit", 4, 8.0), ("mekanism:elite_control_circuit", 2, 5.0), ("mekanism:basic_energy_cube", 1, 6.0),
    ("ae2:cell_component_16k", 2, 6.0), ("ae2:engineering_processor", 8, 6.0), ("create:mechanical_crafter", 8, 6.0),
    ("pneumaticcraft:printed_circuit_board", 4, 6.0), ("mekanism:ingot_refined_obsidian", 4, 4.0), ("ad_astra:desh_ingot", 8, 4.0),
])
table("butin_lune_rare", f"{LUNE}Butin rare de la Lune", f"{LUNE}Rare Moon Loot", "ars_nouveau:source_gem", 0x3B6FD8, [
    ("ars_nouveau:source_gem", 16, 8.0), ("botania:manasteel_ingot", 8, 8.0), ("botania:mana_pearl", 4, 6.0),
    ("malum:soul_stained_steel_ingot", 6, 6.0), ("malum:hallowed_gold_ingot", 6, 6.0), ("forbidden_arcanus:arcane_crystal", 6, 6.0),
    ("embers:ember_crystal", 6, 6.0), ("embers:dawnstone_ingot", 6, 6.0), ("minecraft:amethyst_block", 8, 8.0),
    ("minecraft:ghast_tear", 4, 6.0),
])
table("butin_lune_epique", f"{LUNE}Trésor épique de la Lune", f"{LUNE}Epic Moon Treasure", "botania:mana_diamond", 0x3B6FD8, [
    ("botania:mana_diamond", 2, 6.0), ("botania:terrasteel_ingot", 1, 4.0), ("botania:elementium_ingot", 4, 6.0),
    ("ars_nouveau:source_gem_block", 4, 6.0), ("forbidden_arcanus:stellarite_piece", 2, 5.0), ("forbidden_arcanus:deorum_ingot", 6, 6.0),
    ("malum:block_of_soul_stained_steel", 1, 5.0), ("minecraft:nether_star", 1, 2.0), ("embers:ember_crystal_cluster", 2, 5.0),
])
table("tresor_eternite", "&dTrésor de l'Éternité", "&dTreasure of Eternity", "minecraft:nether_star", 0xC77DFF, [
    ("minecraft:nether_star", 2, 6.0), ("minecraft:netherite_block", 1, 4.0), ("minecraft:enchanted_golden_apple", 3, 6.0),
    ("minecraft:totem_of_undying", 2, 6.0), ("minecraft:elytra", 1, 3.0), ("minecraft:dragon_head", 1, 4.0),
    ("minecraft:beacon", 1, 4.0), ("minecraft:diamond_block", 8, 6.0),
])


# ------------------------------------------------------------------ groupes de chapitres
# (cle, voie, titre fr, titre en). Les trois cles equinoxe, soleil et lune gardent les IDs de la 0.4.0.
GROUPS = [
    ("equinoxe", "equinoxe", "L'Équinoxe : les bases", "The Equinox: Basics"),
    ("equinoxe_terre", "equinoxe", "L'Équinoxe : terre et table", "The Equinox: Land and Table"),
    ("equinoxe_mondes", "equinoxe", "L'Équinoxe : les autres mondes", "The Equinox: Other Worlds"),
    ("equinoxe_aventure", "equinoxe", "L'Équinoxe : aventure et combat", "The Equinox: Adventure and Combat"),
    ("equinoxe_recueil", "equinoxe", "L'Équinoxe : le grand recueil", "The Equinox: The Great Collection"),
    ("soleil", "soleil", "Voie du Soleil : Create", "Path of the Sun: Create"),
    ("soleil_industrie", "soleil", "Voie du Soleil : industrie", "Path of the Sun: Industry"),
    ("soleil_reseaux", "soleil", "Voie du Soleil : énergie et réseaux", "Path of the Sun: Power and Networks"),
    ("lune", "lune", "Voie de la Lune : les arcanes", "Path of the Moon: The Arcane"),
    ("lune_mysteres", "lune", "Voie de la Lune : mystères", "Path of the Moon: Mysteries"),
]
GROUP_VOIE = {k: v for k, v, _, _ in GROUPS}

# Forme des quetes selon le palier et la voie (facon ATM : hexagones pour les quetes cles,
# une forme propre a chaque voie pour les paliers, carres arrondis pour les quetes optionnelles).
TIER2_SHAPE = {"equinoxe": "octagon", "soleil": "gear", "lune": "diamond"}


class Chapter:
    def __init__(self, key: str, group: str, fr: str, en: str, icon: str,
                 sub_fr: str = "", sub_en: str = "", optional: bool = False):
        self.key, self.group, self.icon = key, group, item(icon)
        self.voie = GROUP_VOIE[group]
        self.title = tr(f"ch.{key}.title", fr, en)  # sans couleur forcee : FTB colore les chapitres finis en vert
        self.subtitle = ""
        if sub_fr:
            self.subtitle = tr(f"ch.{key}.sub", sub_fr + (" &7(optionnel)" if optional else ""),
                               sub_en + (" &7(optional)" if optional else ""))
        self.quests: list[dict] = []
        self.section_of: dict[str, int] = {}
        self.sections: list[str] = []  # texte de survol de l'embleme de chaque section
        self.images: list[dict] = []
        self.grids: dict[str, list[str]] = {}
        self.grid_cols: dict[str, int] = {}
        self.manual = False  # positions et images posees a la main (chapitre d'accueil)
        self.free = False  # chapitre de quetes independantes (boss, bestiaire) : pas de rattachement  # quete centrale -> quetes de collection (petits carres)

    def sec(self, fr: str, en: str):
        """Commence une section du chapitre : une bande horizontale, avec un embleme numerote a gauche."""
        n = len(self.sections)
        self.sections.append(tr(f"ch.{self.key}.sec{n}", COLOR[self.voie] + fr, COLOR[self.voie] + en))

    def a(self, key: str, fr: str, en: str, tasks, deps=(), tier: int = 1, dfr: str = "", den: str = "",
          extra=(), opt: bool = False, icon: str | None = None, rewards=None, shape: str | None = None,
          size: float | None = None, lines=None) -> str:
        """Une quete. tier : 1 etape (25 XP, commun), 2 palier (60 XP, rare), 3 quete cle (120 XP, epique,
        hexagone), 4 accomplissement final (300 XP, Tresor de l'Eternite, grand hexagone), 0 lecture (10 XP).
        dfr / den : "phrase d'ambiance | explication pratique". rewards remplace les recompenses du palier
        (quetes de la 0.4.0 aux recompenses faites main : leurs IDs de recompense ne changent pas).
        lines : texte long, liste de (fr, en) ou "" pour une ligne vide."""
        if not self.sections:
            self.sections.append("")  # section implicite, sans embleme
        quest_id = qid(self.key, key)
        if quest_id in self.section_of:
            raise SystemExit(f"quete en double : {self.key}/{key}")
        if rewards is None:
            if tier == 0:
                rewards = list(extra) + [r_xp(10)]
            else:
                table_key = "tresor_eternite" if tier >= 4 else f"butin_{self.voie}" + {1: "", 2: "_rare", 3: "_epique"}[tier]
                rewards = list(extra) + [r_xp({1: 25, 2: 60, 3: 120, 4: 300}[tier]), r_table(table_key)]
        if tier >= 3 and not fr.startswith("&"):
            fr, en = COLOR[self.voie] + fr, COLOR[self.voie] + en
        base = f"q.{self.key}.{key}"
        desc: list[str] = []
        if lines:
            for n, ln in enumerate(lines):
                desc.append("" if ln == "" else tr(f"{base}.l{n}", ln[0], ln[1]))
        elif dfr or den:
            ffl, _, fin = dfr.partition("|")
            efl, _, ein = den.partition("|")
            if bool(fin.strip()) != bool(ein.strip()) or not ffl.strip() or not efl.strip():
                raise SystemExit(f"description fr/en de forme differente : {self.key}/{key}")
            desc.append(tr(f"{base}.f", "&7&o" + ffl.strip(), "&7&o" + efl.strip()))
            if fin.strip():
                desc += ["", tr(f"{base}.i", fin.strip(), ein.strip())]
        if isinstance(tasks, (str, tuple, dict)):
            tasks = [tasks]
        tasks = [t if isinstance(t, dict) else (t_item(*t) if isinstance(t, tuple) else t_item(t)) for t in tasks]
        if isinstance(deps, str):
            deps = [deps]
        d: dict = {
            "id": quest_id,
            "title": tr(f"{base}.title", fr, en),
            "x": 0.0,
            "y": 0.0,
            "tasks": [dict(t, id=qid(self.key, key, "t", str(n))) for n, t in enumerate(tasks)],
            "rewards": [dict(r, id=qid(self.key, key, "r", str(n))) for n, r in enumerate(rewards)],
        }
        if deps:
            d["dependencies"] = [qid(self.key, k) for k in deps]
        if desc:
            d["description"] = desc
        if icon:
            d["icon"] = item(icon)
        auto_shape, auto_size = {0: ("square", None), 2: (TIER2_SHAPE[self.voie], 1.25), 3: ("hexagon", 1.5),
                                 4: ("hexagon", 2.0)}.get(tier, (None, None))
        if opt and tier <= 1:
            auto_shape = "rsquare"
        if shape or auto_shape:
            d["shape"] = shape or auto_shape
        if size or auto_size:
            d["size"] = float(size or auto_size)
        if opt:
            d["optional"] = True
        self.quests.append(d)
        self.section_of[quest_id] = len(self.sections) - 1
        return key

    def grid(self, hub: str, key: str, items: list[str], xp: int = 5, cols: int | None = None):
        """Collection facon ATM : un petit carre par objet, sans titre (le jeu affiche le nom de l'objet
        dans la langue du joueur), optionnel, lie a la quete hub sans trait (pour garder le dessin lisible)."""
        hub_id = qid(self.key, hub)
        if hub_id not in self.section_of:
            raise SystemExit(f"grille {self.key}/{key} : quete centrale inconnue {hub}")
        lst = self.grids.setdefault(hub_id, [])
        if cols:
            self.grid_cols[hub_id] = cols
        for it in items:
            if isinstance(it, tuple):  # (id, nbt, nom) : objet distingue par son NBT (rayons de Productive Bees)
                iid, nbt, name = it
                k = f"{key}.{name}"
                task = {"type": "item", "item": {"Count": Raw("1b"), "id": item(iid), "tag": nbt},
                        "match_nbt": True, "weak_nbt_match": True}
            else:
                k = f"{key}.{it.replace(':', '.').replace('/', '_')}"
                task = t_item(it)
            quest_id = qid(self.key, k)
            if quest_id in self.section_of:
                raise SystemExit(f"quete en double : {self.key}/{k}")
            self.quests.append({
                "id": quest_id, "x": 0.0, "y": 0.0,
                "tasks": [dict(task, id=qid(self.key, k, "t", "0"))],
                "rewards": [dict(r_xp(xp), id=qid(self.key, k, "r", "0"))],
                "dependencies": [hub_id], "hide_dependency_lines": True,
                "optional": True, "shape": "rsquare", "size": 0.9,
                "hide_details_until_startable": False, "hide_lock_icon": True,
            })
            self.section_of[quest_id] = self.section_of[hub_id]
            lst.append(quest_id)

    def attach(self):
        """Une seule entree par section (facon ATM). Dans chaque section, la premiere quete sans prerequis
        dans la section sert d'entree ; une quete dont aucun prerequis n'est dans sa section y est
        rattachee. Ses liens vers les autres sections restent des prerequis, mais leurs traits sont caches
        pour garder le dessin lisible. En section I, l'entree est la premiere quete du chapitre."""
        if not self.quests:
            return
        # un trait qui traverse une autre section rend le dessin illisible : le prerequis reste, le trait est cache
        for q in self.quests:
            if any(self.section_of.get(d, -1) != self.section_of[q["id"]] for d in q.get("dependencies", [])):
                q["hide_dependency_lines"] = True
        if self.free:
            return
        in_grid = {g for lst in self.grids.values() for g in lst}
        by_sec: dict[int, list] = {}
        for q in self.quests:
            if q["id"] not in in_grid:
                by_sec.setdefault(self.section_of[q["id"]], []).append(q)
        for s, qs in by_sec.items():
            ids = {q["id"] for q in qs}
            by_id = {q["id"]: q for q in qs}
            inner = lambda q: [x for x in q.get("dependencies", []) if x in ids]
            hub = next((q for q in qs if not inner(q)), qs[0])

            def needs(a, b, seen=None) -> bool:  # a depend-il (dans la section) de b ?
                seen = seen if seen is not None else set()
                for x in inner(a):
                    if x == b or (x not in seen and not seen.add(x) and needs(by_id[x], b, seen)):
                        return True
                return False

            if hub.get("dependencies"):  # entree de section reliee a une autre section : l'embleme suffit
                hub["hide_dependency_lines"] = True
            for q in qs:
                if q is hub or inner(q) or needs(hub, q["id"]):
                    continue
                outer = q.get("dependencies", [])
                q["dependencies"] = [hub["id"]] + list(outer)
                if outer:
                    q["hide_dependency_lines"] = True

    def layout(self, dx: float = 1.6, dy: float = 1.3, cell: float = 1.05, gap: float = 2.75,
               band_width: float = 30.0):
        """Disposition facon ATM : chaque section est un arbre qui pousse vers la droite (une colonne par
        etape, les branches s'ecartent en eventail), les sections se suivent de gauche a droite le long
        d'une ligne centrale et passent a la ligne quand le chapitre devient trop large. Les grilles de
        collection se placent en bloc a droite de leur quete centrale."""
        by_id = {q["id"]: q for q in self.quests}
        in_grid = {g for lst in self.grids.values() for g in lst}
        blocks = []  # (section, largeur, hauteur, positions relatives, centre y relatif)
        for s, hover in enumerate(self.sections):
            qs = [q for q in self.quests if self.section_of[q["id"]] == s and q["id"] not in in_grid]
            if not qs:
                continue
            ids = {q["id"] for q in qs}
            depth: dict[str, int] = {}

            def d(q) -> int:
                if q["id"] not in depth:
                    deps = [by_id[x] for x in q.get("dependencies", []) if x in ids]
                    depth[q["id"]] = 1 + max((d(p) for p in deps), default=-1)
                return depth[q["id"]]

            for q in qs:
                d(q)
            kids: dict[str, list] = {}
            roots = []
            for q in qs:
                deps = [x for x in q.get("dependencies", []) if x in ids]
                if deps:
                    parent = max(deps, key=lambda x: depth[x])
                    kids.setdefault(parent, []).append(q)
                else:
                    roots.append(q)
            pos: dict[str, tuple[float, float]] = {}
            cursor = [0.0]

            def place(q) -> float:
                x = depth[q["id"]] * dx
                ks = kids.get(q["id"], [])
                leaves = [k for k in ks if not kids.get(k["id"]) and not self.grids.get(k["id"])]
                ys = []
                if len(leaves) > 4:  # beaucoup de feuilles : un bloc compact plutot qu'une colonne
                    cols = math.ceil(len(leaves) / 4)
                    rows = math.ceil(len(leaves) / cols)
                    top = cursor[0]
                    for n, k in enumerate(leaves):
                        pos[k["id"]] = ((depth[q["id"]] + 1) * dx + (n % cols) * dx * 0.85, top + (n // cols) * dy)
                    ys.append(top + (rows - 1) * dy / 2)
                    cursor[0] = top + rows * dy
                    ks = [k for k in ks if k not in leaves]
                g = self.grids.get(q["id"], [])
                grid_y = None
                if g:  # grille a droite de la quete, avant ses autres branches
                    cols = self.grid_cols.get(q["id"]) or min(8, max(3, math.ceil(math.sqrt(len(g) * 2))))
                    rows = math.ceil(len(g) / cols)
                    top = cursor[0]
                    for n, gid in enumerate(g):
                        pos[gid] = (x + dx + (n % cols) * cell, top + (n // cols) * cell)
                    grid_y = top + (rows - 1) * cell / 2
                    cursor[0] = top + rows * cell + (dy - cell) + 0.4
                ys += [place(k) for k in ks]
                if grid_y is not None:
                    pos[q["id"]] = (x, grid_y)
                    return grid_y
                if ys:
                    y = (min(ys) + max(ys)) / 2
                else:
                    size = q.get("size", 1.0)
                    y = cursor[0] + max(0.0, size - 1.0) / 2
                    cursor[0] += max(dy, size + 0.35)
                pos[q["id"]] = (x, y)
                return y

            for r in roots:
                place(r)
                cursor[0] += dy * 0.35
            xs = [p[0] for p in pos.values()]
            ys = [p[1] for p in pos.values()]
            hub_y = pos[roots[0]["id"]][1] if roots else (min(ys) + max(ys)) / 2
            blocks.append((s, hover, max(xs) - min(xs), min(ys), max(ys), pos, hub_y))
        # enchainement des sections de gauche a droite, retour a la ligne si trop large
        x0, band_top, band_bottom, line = 0.0, 0.0, 0.0, []
        bands = []
        for b in blocks:
            if line and x0 + b[2] > band_width:
                bands.append(line)
                line, x0 = [], 0.0
            line.append((x0, b))
            x0 += b[2] + gap
        if line:
            bands.append(line)
        y_off = 0.0
        for line in bands:
            up = max(b[6] - b[3] for _, b in line)      # place au-dessus de la ligne centrale
            down = max(b[4] - b[6] for _, b in line)    # place en dessous
            spine = y_off + up
            for bx, (s, hover, w, ymin, ymax, pos, hub_y) in line:
                for qid_, (x, y) in pos.items():
                    by_id[qid_]["x"] = round(bx + x, 3)
                    by_id[qid_]["y"] = round(spine + (y - hub_y), 3)
                if hover:
                    self.images.append({
                        "x": round(bx - 1.45, 3), "y": round(spine, 3), "width": 1.1, "height": 1.1, "rotation": 0.0,
                        "image": f"{NS}:textures/quests/{self.voie}_{min(s + 1, len(ROMAN))}.png",
                        "hover": [hover],
                    })
            y_off = spine + down + gap + 0.5

    def layout_old(self, dx: float = 1.75, dy: float = 1.5, gap: float = 1.25):
        """Place les quetes : chaque section est un arbre (une colonne par profondeur de dependances dans
        la section, rangee pour limiter les croisements), les sections sont empilees de haut en bas."""
        by_id = {q["id"]: q for q in self.quests}
        top = 0.0
        for s, hover in enumerate(self.sections):
            qs = [q for q in self.quests if self.section_of[q["id"]] == s]
            if not qs:
                continue
            ids = {q["id"] for q in qs}
            depth: dict[str, int] = {}

            def d(q) -> int:
                if q["id"] not in depth:
                    deps = [by_id[x] for x in q.get("dependencies", []) if x in ids]
                    depth[q["id"]] = 1 + max((d(p) for p in deps), default=-1)
                return depth[q["id"]]

            cols: dict[int, list] = {}
            for q in qs:
                cols.setdefault(d(q), []).append(q)
            row: dict[str, float] = {}
            for col in sorted(cols):
                lst = cols[col]
                if col > 0:  # ordre par barycentre des parents de la section
                    def bary(q):
                        ps = [row[x] for x in q.get("dependencies", []) if x in row]
                        return (sum(ps) / len(ps)) if ps else 1e9
                    lst.sort(key=bary)
                for i, q in enumerate(lst):
                    row[q["id"]] = i - (len(lst) - 1) / 2
            height = max(len(v) for v in cols.values())
            center = top + (height - 1) / 2 * dy
            for q in qs:
                q["x"] = float(depth[q["id"]] * dx)
                q["y"] = float(center + row[q["id"]] * dy)
            if hover:
                self.images.append({
                    "x": -1.75, "y": float(center), "width": 1.25, "height": 1.25, "rotation": 0.0,
                    "image": f"{NS}:textures/quests/{self.voie}_{min(s + 1, len(ROMAN))}.png",
                    "hover": [hover],
                })
            top += height * dy + gap

    def to_snbt(self, order: int) -> str:
        d = {
            "default_hide_dependency_lines": False,
            "default_quest_shape": "",
            "filename": self.key,
            "group": qid("group", self.group),
            "icon": self.icon,
            "id": qid("chapter", self.key),
            "images": self.images,
            "order_index": order,
            "quest_links": [],
            "quests": self.quests,
            "title": self.title,
        }
        if self.subtitle:
            d["subtitle"] = [self.subtitle]
        return snbt(d) + "\n"


def chap(key, group, fr, en, icon, sub_fr="", sub_en="", optional=False) -> Chapter:
    return Chapter(key, group, fr, en, icon, sub_fr, sub_en, optional)


def chapters() -> list[Chapter]:
    """Ordre des chapitres dans le livre (l'ordre des groupes est celui de GROUPS)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import quetes_equinoxe as E
    import quetes_lune as Lu
    import quetes_soleil as S

    me = sys.modules[__name__]
    out: list[Chapter] = []
    for mod in (E, S, Lu):
        for fn in mod.CHAPITRES:
            out.append(fn(me))
    return out


# ------------------------------------------------------------------ emblemes des sections
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def emblems(dest: Path):
    """Petits emblemes de section (soleil, lune, equinoxe) numerotes en chiffres romains :
    aucun texte a traduire dans l'image, le nom de la section s'affiche au survol."""
    from PIL import Image, ImageDraw, ImageFont

    dest.mkdir(parents=True, exist_ok=True)
    for voie in ("soleil", "lune", "equinoxe"):
        for n, num in enumerate(ROMAN, 1):
            s = 128
            im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
            dr = ImageDraw.Draw(im)
            if voie == "soleil":
                for k in range(12):
                    a = k * math.pi / 6
                    dr.polygon([(64 + 63 * math.cos(a), 64 + 63 * math.sin(a)),
                                (64 + 42 * math.cos(a + 0.24), 64 + 42 * math.sin(a + 0.24)),
                                (64 + 42 * math.cos(a - 0.24), 64 + 42 * math.sin(a - 0.24))], fill=(242, 140, 40))
                dr.ellipse((20, 20, 108, 108), fill=(224, 112, 20), outline=(255, 214, 120), width=5)
            elif voie == "lune":
                dr.ellipse((8, 8, 120, 120), fill=(40, 78, 170), outline=(190, 210, 255), width=5)
                dr.ellipse((62, 18, 104, 60), fill=(70, 110, 205))
                dr.ellipse((30, 70, 52, 92), fill=(70, 110, 205))
            else:
                dr.pieslice((8, 8, 120, 120), 90, 270, fill=(59, 111, 216))
                dr.pieslice((8, 8, 120, 120), 270, 90, fill=(242, 140, 40))
                dr.ellipse((8, 8, 120, 120), outline=(250, 232, 170), width=5)
                dr.ellipse((28, 28, 100, 100), fill=(200, 160, 70))
            try:
                font = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 48 if len(num) < 3 else 36)
            except OSError:
                font = ImageFont.load_default(size=42)
            box = dr.textbbox((0, 0), num, font=font)
            w, h = box[2] - box[0], box[3] - box[1]
            xy = ((s - w) / 2 - box[0], (s - h) / 2 - box[1])
            dr.text((xy[0] + 3, xy[1] + 3), num, font=font, fill=(20, 20, 30, 200))
            dr.text(xy, num, font=font, fill=(255, 250, 235))
            im.save(dest / f"{voie}_{n}.png")


def banner(dest: Path, logo: Path):
    """Grande banniere du chapitre d'accueil : ciel de l'equinoxe (soleil orange a gauche, nuit bleue
    etoilee a droite), logo du pack au centre. Image dessinee ici, sans texte a traduire."""
    import random
    from PIL import Image, ImageDraw, ImageFilter

    W, H = 1024, 320
    im = Image.new("RGBA", (W, H))
    px = im.load()
    for x in range(W):
        t = x / (W - 1)
        for y in range(H):
            v = y / (H - 1)
            day = (int(250 - 40 * v), int(160 - 50 * v), int(60 - 20 * v))
            night = (int(22 + 10 * v), int(36 + 14 * v), int(92 + 30 * v))
            k = min(1.0, max(0.0, (t - 0.32) / 0.36))
            k = k * k * (3 - 2 * k)
            px[x, y] = tuple(int(day[i] * (1 - k) + night[i] * k) for i in range(3)) + (255,)
    dr = ImageDraw.Draw(im)
    rnd = random.Random(8)
    for _ in range(140):  # etoiles cote nuit
        x, y = rnd.randint(int(W * 0.58), W - 4), rnd.randint(4, H - 4)
        r = rnd.choice((1, 1, 1, 2))
        dr.ellipse((x - r, y - r, x + r, y + r), fill=(235, 240, 255, rnd.randint(140, 255)))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    sx, sy = 150, 120  # soleil
    for k in range(16):
        a = k * math.pi / 8
        gd.polygon([(sx + 105 * math.cos(a), sy + 105 * math.sin(a)), (sx + 62 * math.cos(a + 0.17), sy + 62 * math.sin(a + 0.17)),
                    (sx + 62 * math.cos(a - 0.17), sy + 62 * math.sin(a - 0.17))], fill=(255, 214, 120, 200))
    gd.ellipse((sx - 58, sy - 58, sx + 58, sy + 58), fill=(255, 180, 60, 255))
    mx, my = 880, 110  # lune
    gd.ellipse((mx - 52, my - 52, mx + 52, my + 52), fill=(214, 226, 255, 255))
    gd.ellipse((mx - 26, my - 66, mx + 70, my + 30), fill=(0, 0, 0, 0))
    halo = glow.filter(ImageFilter.GaussianBlur(14))
    im = Image.alpha_composite(im, halo)
    im = Image.alpha_composite(im, glow)
    cut = Image.new("L", (W, H), 0)  # croissant : on retire la partie ombree de la lune
    ImageDraw.Draw(cut).ellipse((mx - 24, my - 64, mx + 72, my + 32), fill=255)
    night_px = Image.new("RGBA", (W, H))
    npx = night_px.load()
    for x in range(mx - 30, min(W, mx + 76)):
        for y in range(max(0, my - 70), my + 36):
            npx[x, y] = px[x, y]
    im.paste(night_px, (0, 0), cut)
    hills = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hills)
    pts = [(0, H)] + [(x, int(H * 0.80 + 18 * math.sin(x / 70) + 10 * math.sin(x / 23))) for x in range(0, W + 1, 8)] + [(W, H)]
    hd.polygon(pts, fill=(24, 30, 48, 235))
    im = Image.alpha_composite(im, hills)
    if logo.exists():
        lg = Image.open(logo).convert("RGBA")
        lw = int(W * 0.78)
        lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        a = lg.split()[3].point(lambda v: v * 0.6)
        shadow.paste((0, 0, 0, 255), ((W - lw) // 2 + 4, 124), a)
        im = Image.alpha_composite(im, shadow.filter(ImageFilter.GaussianBlur(4)))
        im.alpha_composite(lg, ((W - lw) // 2, 120))
    frame = ImageDraw.Draw(im)
    frame.rounded_rectangle((2, 2, W - 3, H - 3), radius=18, outline=(250, 232, 170, 255), width=4)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, W - 1, H - 1), radius=20, fill=255)
    im.putalpha(mask)
    dest.mkdir(parents=True, exist_ok=True)
    im.save(dest / "banniere.png")


# ------------------------------------------------------------------ sortie
def main(argv: list[str]):
    if not argv:
        print(__doc__)
        sys.exit(1)
    out = Path(argv[0])
    assets = out.resolve().parents[2] / "kubejs" / "assets" / NS
    for k, voie, fr, en in GROUPS:
        tr(f"group.{k}", COLOR[voie] + fr, COLOR[voie] + en)
    tr("book.title", f"{SOL}Eternal &9Craft", f"{SOL}Eternal &9Craft")
    chaps = chapters()
    if len(argv) > 1:
        known = set(Path(argv[1]).read_text(encoding="utf-8").split())
        missing = sorted(i for i in USED_ITEMS if i not in known)
        missing += sorted(f"[tag] #{t}" for t in TAGS if "#" + t not in known)
        if len(argv) > 2:  # fichier des entites et dimensions du pack
            known_ents = set(Path(argv[2]).read_text(encoding="utf-8").split())
            missing += sorted(f"[entite] {e}" for e in ENTITIES if e not in known_ents)
            missing += sorted(f"[dimension] {d}" for d in DIMS if d not in known_ents)
        if missing:
            raise SystemExit(f"{len(missing)} introuvables dans le pack :\n  " + "\n  ".join(missing))
    for c in chaps:
        if not c.manual:
            c.attach()
            c.layout()
        ids = {q["id"] for q in c.quests}
        for q in c.quests:
            for dep in q.get("dependencies", []):
                if dep not in ids:
                    raise SystemExit(f"dependance inconnue dans {c.key} : {q['title']}")
    errs = [e for c in chaps for e in check_format({"title": c.title, "subtitle": c.subtitle, "quests": c.quests,
                                                    "images": c.images}, c.key)]
    errs += [e for lang, d in LANG.items() for k, v in d.items() for e in check_format(v, f"{lang}:{k}")]
    if errs:
        raise SystemExit("texte mal formate pour FTB Quests :\n  " + "\n  ".join(errs))
    if out.exists():
        shutil.rmtree(out)
    (out / "chapters").mkdir(parents=True)
    (out / "reward_tables").mkdir()
    data = {
        "default_autoclaim_rewards": "disabled",
        "default_consume_items": False,
        "default_quest_disable_jei": False,
        "default_quest_shape": "circle",
        "default_reward_team": False,
        "detection_delay": 20,
        "disable_gui": False,
        "drop_loot_crates": False,
        "emergency_items_cooldown": 300,
        "grid_scale": 0.5,
        "icon": "minecraft:clock",
        "lock_message": "",
        "loot_crate_no_drop": {"boss": 0, "monster": 600, "passive": 4000},
        "pause_game": False,
        "progression_mode": "flexible",
        "title": "{" + NS + ".book.title}",
        "version": 13,
    }
    (out / "data.snbt").write_text(snbt(data) + "\n", encoding="utf-8", newline="\n")
    groups = {"chapter_groups": [{"id": qid("group", k), "title": "{" + f"{NS}.group.{k}" + "}"} for k, *_ in GROUPS]}
    (out / "chapter_groups.snbt").write_text(snbt(groups) + "\n", encoding="utf-8", newline="\n")
    order: dict[str, int] = {}
    for c in chaps:
        n = order.get(c.group, 0)
        order[c.group] = n + 1
        (out / "chapters" / f"{c.key}.snbt").write_text(c.to_snbt(n), encoding="utf-8", newline="\n")
    for n, (key, t) in enumerate(TABLES.items()):
        d = dict(t, order_index=n)
        (out / "reward_tables" / f"{key}.snbt").write_text(snbt(d) + "\n", encoding="utf-8", newline="\n")
    (assets / "lang").mkdir(parents=True, exist_ok=True)
    for lang, d in LANG.items():
        (assets / "lang" / f"{lang}.json").write_text(json.dumps(dict(sorted(d.items())), ensure_ascii=False, indent=1) + "\n",
                                                     encoding="utf-8", newline="\n")
    emblems(assets / "textures" / "quests")
    banner(assets / "textures" / "quests", out.resolve().parents[2] / "config" / "fancymenu" / "assets" / "eternal_craft_logo.png")
    nq = sum(len(c.quests) for c in chaps)
    print(f"quetes : {len(chaps)} chapitres, {nq} quetes, {len(TABLES)} tables, {len(LANG['fr_fr'])} textes traduits")
    for c in chaps:
        print(f"  {c.key}: {len(c.quests)}")


if __name__ == "__main__":
    main(sys.argv[1:])
