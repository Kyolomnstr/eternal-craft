"""Genere les quetes FTB Quests d'Eternal Craft (format SNBT de FTB Quests 2001.x, Minecraft 1.20.1).

Usage (depuis la racine de l'instance Prism) :
    python tools/quetes.py <dossier de sortie> [ids.txt]

Le dossier de sortie recoit data.snbt, chapter_groups.snbt, chapters/ et reward_tables/ :
c'est le contenu de minecraft/config/ftbquests/quests. Avec ids.txt (un ID d'objet par ligne,
extrait des jars du pack), chaque objet utilise est verifie et le script s'arrete s'il en manque un.

Theme : l'equinoxe. Voie du Soleil (technologie, orange), Voie de la Lune (magie, bleu),
chapitres communs de l'Equinoxe. Les IDs FTB Quests sont stables : derives du nom de chaque element.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

SOL, LUNE, EQ = "&6", "&9", "&e"  # orange = soleil, bleu = lune, or pale = equinoxe
USED_ITEMS: set[str] = set()


def qid(*key: str) -> str:
    """ID FTB Quests stable (16 chiffres hexa, jamais 0 en tete pour rester un long positif)."""
    h = hashlib.sha1("/".join(key).encode()).hexdigest()[:16].upper()
    return ("1" + h[1:]) if h[0] in "089ABCDEF" else h


def as_long(hex_id: str) -> str:
    return f"{int(hex_id, 16)}L"


# ------------------------------------------------------------------ ecriture SNBT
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


class Raw:
    def __init__(self, s: str):
        self.s = s


def L(n: int) -> Raw:
    return Raw(f"{n}L")


def item(i: str) -> str:
    USED_ITEMS.add(i)
    return i


def tag_filter(tag: str) -> dict:
    """Accepte n'importe quel objet d'un tag (mod Item Filters)."""
    return {"Count": Raw("1b"), "id": "itemfilters:tag", "tag": {"value": tag}}


# ------------------------------------------------------------------ taches et recompenses
def t_item(i: str, n: int = 1) -> dict:
    d = {"type": "item", "item": item(i)}
    if n > 1:
        d["count"] = L(n)
    return d


def t_tag(tag: str, n: int = 1, icon: str | None = None, title: str | None = None) -> dict:
    d = {"type": "item", "item": tag_filter(tag)}
    if n > 1:
        d["count"] = L(n)
    if icon:
        d["icon"] = item(icon)
    if title:
        d["title"] = title
    return d


def t_check(title: str | None = None) -> dict:
    d = {"type": "checkmark"}
    if title:
        d["title"] = title
    return d


def t_kill(entity: str, n: int = 1, icon: str | None = None) -> dict:
    d = {"type": "kill", "entity": entity, "value": L(n)}
    if icon:
        d["icon"] = item(icon)
    return d


DIMS: set[str] = set()


def t_dim(dim: str, icon: str | None = None) -> dict:
    """Aller dans une dimension."""
    DIMS.add(dim)
    d = {"type": "dimension", "dimension": dim}
    if icon:
        d["icon"] = item(icon)
    return d


ENTITIES: set[str] = set()


def kill(entity: str, n: int = 1, icon: str | None = None) -> dict:
    ENTITIES.add(entity)
    return t_kill(entity, n, icon)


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


def table(key: str, title: str, icon: str, color: int, entries: list[tuple[str, int, float]]):
    TABLES[key] = {
        "id": qid("table", key),
        "title": title,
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


table("butin_equinoxe", f"{EQ}Butin de l'Équinoxe", "minecraft:chest", 0xE8C872, [
    ("minecraft:bread", 16, 10.0), ("minecraft:torch", 32, 10.0), ("minecraft:iron_ingot", 8, 8.0),
    ("minecraft:gold_ingot", 6, 6.0), ("minecraft:copper_ingot", 16, 8.0), ("minecraft:coal", 24, 8.0),
    ("minecraft:lapis_lazuli", 12, 5.0), ("minecraft:redstone", 16, 5.0), ("minecraft:ender_pearl", 2, 3.0),
    ("minecraft:diamond", 2, 1.5), ("minecraft:name_tag", 1, 2.0), ("minecraft:saddle", 1, 2.0),
])
table("butin_soleil", f"{SOL}Butin du Soleil", "create:cogwheel", 0xF28C28, [
    ("create:andesite_alloy", 16, 10.0), ("create:cogwheel", 8, 8.0), ("create:shaft", 16, 8.0),
    ("create:zinc_ingot", 8, 8.0), ("minecraft:copper_ingot", 16, 8.0), ("minecraft:iron_ingot", 12, 8.0),
    ("create:brass_ingot", 6, 5.0), ("create:belt_connector", 8, 5.0), ("create:andesite_casing", 8, 5.0),
    ("create:precision_mechanism", 1, 1.5), ("create:electron_tube", 4, 2.0),
])
table("butin_lune", f"{LUNE}Butin de la Lune", "minecraft:amethyst_shard", 0x3B6FD8, [
    ("minecraft:amethyst_shard", 16, 10.0), ("minecraft:lapis_lazuli", 16, 10.0), ("minecraft:glowstone_dust", 16, 8.0),
    ("minecraft:ender_pearl", 4, 6.0), ("minecraft:experience_bottle", 8, 6.0), ("minecraft:blaze_powder", 4, 5.0),
    ("minecraft:ghast_tear", 2, 2.0), ("minecraft:diamond", 2, 1.5), ("minecraft:nether_wart", 8, 6.0),
])
# Paliers de rarete (comme les tables commun -> mythique d'ATM, avec nos propres listes) :
# commun (ci-dessus) -> rare -> epique, une serie par voie, puis le Tresor de l'Eternite, commun aux trois.
table("butin_equinoxe_rare", f"{EQ}Butin rare de l'Équinoxe", "minecraft:barrel", 0xE8C872, [
    ("minecraft:diamond", 3, 8.0), ("minecraft:emerald", 8, 8.0), ("minecraft:golden_apple", 2, 8.0),
    ("minecraft:ender_pearl", 8, 8.0), ("minecraft:experience_bottle", 16, 8.0), ("minecraft:name_tag", 2, 6.0),
    ("minecraft:saddle", 1, 5.0), ("waystones:warp_stone", 1, 4.0),
    ("minecraft:obsidian", 16, 6.0), ("minecraft:blaze_rod", 6, 6.0),
])
table("butin_equinoxe_epique", f"{EQ}Trésor épique de l'Équinoxe", "minecraft:ender_chest", 0xE8C872, [
    ("minecraft:netherite_scrap", 2, 8.0), ("minecraft:totem_of_undying", 1, 6.0), ("minecraft:enchanted_golden_apple", 1, 4.0),
    ("minecraft:diamond_block", 1, 6.0), ("minecraft:music_disc_pigstep", 1, 4.0), ("minecraft:heart_of_the_sea", 1, 4.0),
    ("minecraft:shulker_shell", 4, 6.0), ("minecraft:trident", 1, 3.0), ("minecraft:emerald_block", 2, 6.0),
])
table("butin_soleil_rare", f"{SOL}Butin rare du Soleil", "create:precision_mechanism", 0xF28C28, [
    ("create:precision_mechanism", 2, 8.0), ("create:blaze_burner", 1, 6.0), ("create:brass_casing", 16, 8.0),
    ("mekanism:basic_control_circuit", 4, 8.0), ("mekanism:steel_casing", 1, 6.0), ("mekanism:ingot_osmium", 16, 8.0),
    ("ae2:fluix_crystal", 16, 8.0), ("ae2:certus_quartz_crystal", 16, 8.0), ("immersiveengineering:ingot_steel", 12, 8.0),
    ("pneumaticcraft:ingot_iron_compressed", 12, 8.0), ("ad_astra:steel_ingot", 8, 6.0),
])
table("butin_soleil_epique", f"{SOL}Trésor épique du Soleil", "mekanism:elite_control_circuit", 0xF28C28, [
    ("mekanism:advanced_control_circuit", 4, 8.0), ("mekanism:elite_control_circuit", 2, 5.0), ("mekanism:basic_energy_cube", 1, 6.0),
    ("ae2:cell_component_16k", 2, 6.0), ("ae2:engineering_processor", 8, 6.0), ("create:mechanical_crafter", 8, 6.0),
    ("pneumaticcraft:printed_circuit_board", 4, 6.0), ("mekanism:ingot_refined_obsidian", 4, 4.0), ("ad_astra:desh_ingot", 8, 4.0),
])
table("butin_lune_rare", f"{LUNE}Butin rare de la Lune", "ars_nouveau:source_gem", 0x3B6FD8, [
    ("ars_nouveau:source_gem", 16, 8.0), ("botania:manasteel_ingot", 8, 8.0), ("botania:mana_pearl", 4, 6.0),
    ("malum:soul_stained_steel_ingot", 6, 6.0), ("malum:hallowed_gold_ingot", 6, 6.0), ("forbidden_arcanus:arcane_crystal", 6, 6.0),
    ("embers:ember_crystal", 6, 6.0), ("embers:dawnstone_ingot", 6, 6.0), ("minecraft:amethyst_block", 8, 8.0),
    ("minecraft:ghast_tear", 4, 6.0),
])
table("butin_lune_epique", f"{LUNE}Trésor épique de la Lune", "botania:mana_diamond", 0x3B6FD8, [
    ("botania:mana_diamond", 2, 6.0), ("botania:terrasteel_ingot", 1, 4.0), ("botania:elementium_ingot", 4, 6.0),
    ("ars_nouveau:source_gem_block", 4, 6.0), ("forbidden_arcanus:stellarite_piece", 2, 5.0), ("forbidden_arcanus:deorum_ingot", 6, 6.0),
    ("malum:block_of_soul_stained_steel", 1, 5.0), ("minecraft:nether_star", 1, 2.0), ("embers:ember_crystal_cluster", 2, 5.0),
])
table("tresor_eternite", "&dTrésor de l'Éternité", "minecraft:nether_star", 0xC77DFF, [
    ("minecraft:nether_star", 2, 6.0), ("minecraft:netherite_block", 1, 4.0), ("minecraft:enchanted_golden_apple", 3, 6.0),
    ("minecraft:totem_of_undying", 2, 6.0), ("minecraft:elytra", 1, 3.0), ("minecraft:dragon_head", 1, 4.0),
    ("minecraft:beacon", 1, 4.0), ("minecraft:diamond_block", 8, 6.0),
])


# ------------------------------------------------------------------ chapitres
GROUPS = [
    ("equinoxe", f"{EQ}L'Équinoxe"),
    ("soleil", f"{SOL}Voie du Soleil"),
    ("lune", f"{LUNE}Voie de la Lune"),
]


class Chapter:
    def __init__(self, key: str, group: str, title: str, icon: str, subtitle: str = "", optional: bool = False):
        self.key, self.group, self.title, self.icon = key, group, title, item(icon)
        self.subtitle = subtitle + (" &7(optionnel)" if optional else "")
        self.quests: list[dict] = []

    def q(self, key: str, title: str, x: float, y: float, tasks: list[dict], rewards: list[dict] = (),
          deps: list[str] = (), desc: list[str] = (), sub: str = "", icon: str | None = None,
          shape: str | None = None, size: float | None = None, optional: bool = False) -> str:
        quest_id = qid(self.key, key)
        d: dict = {
            "id": quest_id,
            "title": title,
            "x": float(x),
            "y": float(y),
            "tasks": [dict(t, id=qid(self.key, key, "t", str(n))) for n, t in enumerate(tasks)],
            "rewards": [dict(r, id=qid(self.key, key, "r", str(n))) for n, r in enumerate(rewards)],
        }
        if deps:
            d["dependencies"] = [qid(self.key, k) for k in deps]
        if desc:
            d["description"] = list(desc)
        if sub:
            d["subtitle"] = sub
        if icon:
            d["icon"] = item(icon)
        if shape:
            d["shape"] = shape
        if size:
            d["size"] = float(size)
        if optional:
            d["optional"] = True
        self.quests.append(d)
        return key

    # Quete "a la ATM" : XP + un tirage dans la table de la voie, selon le palier.
    #   1 = etape (25 XP, commun)   2 = palier (60 XP, rare)   3 = quete cle (120 XP, epique, hexagone)
    #   4 = accomplissement final (300 XP, Tresor de l'Eternite, grand hexagone)
    def a(self, key: str, title: str, tasks, deps=(), tier: int = 1, desc: str = "", extra=(),
          opt: bool = False, icon: str | None = None, sub: str = "") -> str:
        voie = self.group
        table_key = "tresor_eternite" if tier >= 4 else f"butin_{voie}" + {1: "", 2: "_rare", 3: "_epique"}[tier]
        rewards = list(extra) + [r_xp({1: 25, 2: 60, 3: 120, 4: 300}[tier]), r_table(table_key)]
        lines = []
        if desc:
            flav, _, info = desc.partition("|")
            lines.append("&7&o" + flav.strip())
            if info.strip():
                lines += ["", info.strip()]
        shape, size = {3: ("hexagon", 1.5), 4: ("hexagon", 2.0)}.get(tier, (None, None))
        if isinstance(tasks, (str, tuple, dict)):
            tasks = [tasks]
        tasks = [t if isinstance(t, dict) else (t_item(*t) if isinstance(t, tuple) else t_item(t)) for t in tasks]
        if isinstance(deps, str):
            deps = [deps]
        self.q(key, title, 0, 0, tasks, rewards, list(deps), lines, sub=sub, icon=icon, shape=shape, size=size, optional=opt)
        self.auto = True
        return key

    def layout(self, dx: float = 2.0, dy: float = 1.5):
        """Place les quetes automatiquement : une colonne par profondeur de dependances."""
        if not getattr(self, "auto", False):
            return
        by_id = {q["id"]: q for q in self.quests}
        depth: dict[str, int] = {}

        def d(q) -> int:
            if q["id"] not in depth:
                deps = [by_id[x] for x in q.get("dependencies", []) if x in by_id]
                depth[q["id"]] = 1 + max((d(p) for p in deps), default=-1)
            return depth[q["id"]]

        cols: dict[int, list] = {}
        for q in self.quests:
            cols.setdefault(d(q), []).append(q)
        for col, qs in cols.items():
            for i, q in enumerate(qs):
                q["x"] = float(col * dx)
                q["y"] = float((i - (len(qs) - 1) / 2) * dy)

    def to_snbt(self, order: int) -> str:
        d = {
            "default_hide_dependency_lines": False,
            "default_quest_shape": "",
            "filename": self.key,
            "group": qid("group", self.group),
            "icon": self.icon,
            "id": qid("chapter", self.key),
            "images": [],
            "order_index": order,
            "quest_links": [],
            "quests": self.quests,
            "title": self.title,
        }
        if self.subtitle:
            d["subtitle"] = [self.subtitle]
        return snbt(d) + "\n"


def premiers_pas() -> Chapter:
    c = Chapter("premiers_pas", "equinoxe", f"{EQ}Premiers pas", "minecraft:oak_sapling",
                "Le début de tout. Deux voies s'ouvriront ensuite.")
    c.q("bienvenue", f"{EQ}Bienvenue dans Eternal Craft", 0, 0, [t_check("C'est parti !")],
        [r_item("minecraft:bread", 8), r_item("minecraft:torch", 16)],
        desc=[
            "&7&oLe soleil se lève, la lune n'est jamais loin.",
            "",
            "Eternal Craft est un monde fait pour durer des années. Ce livre de quêtes te guide sans te presser :",
            "",
            f"{EQ}L'Équinoxe&r : les bases, l'exploration, la vie de tous les jours.",
            f"{SOL}Voie du Soleil&r : machines, engrenages et technologie.",
            f"{LUNE}Voie de la Lune&r : magie, rituels et mystères.",
            "",
            "Rien n'est obligatoire : suis l'ordre qui te plaît. En équipe, la progression est partagée.",
        ],
        sub="Lis-moi d'abord", shape="hexagon", size=2.0, icon="minecraft:clock")
    # Les outils du pack, a gauche de la quete de bienvenue (cases a cocher, petites recompenses).
    c.q("jei", "Le grand livre des recettes", -2.5, -3, [t_check("Compris")], [r_xp(10)], deps=["bienvenue"],
        icon="minecraft:knowledge_book", sub="JEI",
        desc=["&7&oPersonne ne connaît par cœur les recettes de 360 mods. Même pas les plus vieux sages.", "",
              "À droite de ton inventaire, la liste JEI montre tous les objets. Survole un objet et appuie sur "
              "&eR&r pour sa recette, sur &eU&r pour voir à quoi il sert. Tape un nom dans la barre en bas pour chercher."])
    c.q("carte", "Ne jamais se perdre", -2.5, -1.5, [t_check("Compris")], [r_item("minecraft:compass"), r_xp(10)],
        deps=["bienvenue"], icon="minecraft:filled_map", sub="Carte Xaero",
        desc=["&7&oLe monde est grand. Ta mémoire, un peu moins.", "",
              "La mini-carte est en haut de l'écran. &eM&r ouvre la grande carte, &eB&r crée un point de passage "
              "(maison, mine, base d'un ami). Tes morts y sont marquées aussi."])
    c.q("claims", "Tes terres", -2.5, 0, [t_check("Compris")], [r_item("minecraft:oak_sign", 4), r_xp(10)],
        deps=["bienvenue"], icon="minecraft:white_banner", sub="Open Parties and Claims",
        desc=["&7&oUn coin de monde rien qu'à toi, que personne ne viendra creuser.", "",
              "Sur la grande carte (&eM&r), clic droit sur les chunks pour les protéger. Les membres de ton groupe "
              "peuvent y construire, les autres non."])
    c.q("vocal", "Une voix dans la nuit", -2.5, 1.5, [t_check("Compris")], [r_xp(10)], deps=["bienvenue"],
        icon="minecraft:note_block", sub="Simple Voice Chat",
        desc=["&7&oParler à quelqu'un au fond d'une mine, c'est quand même plus chaleureux.", "",
              "Le chat vocal marche par proximité : plus on est près, mieux on s'entend. &eV&r ouvre les réglages "
              "(micro, volume, groupes, et le mode : appuyer pour parler ou détection de la voix)."])
    c.q("equipe", "Jouer ensemble", -2.5, 3, [t_check("C'est fait")], [r_item("minecraft:cake"), r_xp(20)],
        deps=["bienvenue"], icon="minecraft:cake", sub="FTB Teams",
        desc=["&7&oUne aventure qui dure des années se vit mieux à plusieurs.", "",
              "Tape &e/ftbteams party create&r pour créer ton équipe, puis &e/ftbteams party invite <pseudo>&r. "
              "Dans une équipe, les quêtes faites par l'un comptent pour tous."])
    c.q("bois", "Coupe du bois", 2.5, 0, [t_tag("minecraft:logs", 16, "minecraft:oak_log", "16 bûches (n'importe lesquelles)")],
        [r_item("minecraft:apple", 4), r_xp(10)], deps=["bienvenue"],
        desc=["&7&oToute grande aventure commence par un arbre un peu moins grand."])
    c.q("etabli", "Un établi", 4.5, -1, [t_item("minecraft:crafting_table")], [r_item("minecraft:stick", 16)],
        deps=["bois"], desc=["&7&oQuatre planches, une infinité de possibilités."])
    c.q("pierre", "L'âge de pierre", 4.5, 1, [t_item("minecraft:stone_pickaxe"), t_tag("forge:cobblestone", 32, "minecraft:cobblestone", "32 pierres taillées")],
        [r_item("minecraft:coal", 8), r_xp(15)], deps=["bois"],
        desc=["&7&oLe bois, c'est bien. La pierre, c'est mieux. Le diamant... patience."])
    c.q("four", "Un four", 6.5, 1, [t_item("minecraft:furnace")], [r_item("minecraft:charcoal", 8)], deps=["pierre"],
        desc=["&7&oFais cuire ta viande : les zombies n'apprécient pas les gens bien nourris."])
    c.q("lit", "Une bonne nuit", 6.5, -1, [t_tag("minecraft:beds", 1, "minecraft:red_bed", "Un lit")],
        [r_item("minecraft:cooked_beef", 8), r_xp(15)], deps=["etabli"],
        desc=["&7&oLa nuit appartient à la lune. Toi, tu as le droit de dormir."])
    c.q("zombie", "Première nuit", 8.5, -1, [t_kill("minecraft:zombie", 1, "minecraft:zombie_head")],
        [r_item("minecraft:shield"), r_xp(20)], deps=["lit"], optional=True,
        desc=["&7&oIl grognait, il est tombé. Tu n'es plus tout à fait un débutant."])
    c.q("fer", "Le fer", 8.5, 1, [t_item("minecraft:iron_ingot", 8)], [r_item("minecraft:bucket"), r_xp(25)], deps=["four"],
        desc=["&7&oLe métal qui fait tourner le monde. Et bientot, les engrenages."])
    c.q("outils_fer", "Outils de fer", 10.5, 2, [t_item("minecraft:iron_pickaxe"), t_item("minecraft:iron_axe")],
        [r_item("minecraft:torch", 32)], deps=["fer"], desc=["&7&oUne pioche qui ne casse pas au premier caillou."])
    c.q("armure_fer", "Armure de fer", 10.5, 0, [t_item("minecraft:iron_chestplate")],
        [r_item("minecraft:golden_apple"), r_xp(25)], deps=["fer"],
        desc=["&7&oLe monde est vaste et pas toujours aimable. Habille-toi chaudement."])
    c.q("sac", "Un sac à dos", 6.5, 3, [t_item("sophisticatedbackpacks:backpack")], [r_item("minecraft:leather", 8)],
        deps=["fer"], desc=["&7&oParce qu'on ramasse toujours plus qu'on ne pensait."])
    c.q("waystone", "Les pierres de passage", 8.5, 3, [t_item("waystones:waystone")], [r_item("minecraft:ender_pearl", 2), r_xp(30)],
        deps=["sac"], optional=True,
        desc=["&7&oCes vieilles pierres relient les lieux que tu as déjà visités. Pratique pour rentrer dîner."])
    c.q("diamant", "Des diamants !", 12.5, 1, [t_item("minecraft:diamond", 3)], [r_table("butin_equinoxe"), r_xp(50)],
        deps=["outils_fer", "armure_fer"], shape="diamond", size=1.5,
        desc=["&7&oIls brillent dans le noir des cavernes, comme de petites étoiles tombées."])
    c.q("enchantement", "La table d'enchantement", 14.5, 2.5, [t_item("minecraft:enchanting_table")],
        [r_item("minecraft:lapis_lazuli", 16), r_item("minecraft:experience_bottle", 8)], deps=["diamant"], optional=True,
        desc=["&7&oUn peu de lapis, un peu d'expérience, et tes outils murmurent des mots anciens."])
    c.q("choix", f"{EQ}Choisis ta voie", 14.5, -0.5, [t_check("Je suis prêt")],
        [r_table("butin_equinoxe"), r_table("butin_equinoxe"), r_xp(100)], deps=["diamant"],
        desc=[
            "&7&oA l'équinoxe, le jour et la nuit sont égaux. À toi de pencher d'un côté... ou des deux.",
            "",
            f"{SOL}Voie du Soleil&r : commence par le chapitre {SOL}Les engrenages&r (Create).",
            f"{LUNE}Voie de la Lune&r : ses chapitres arrivent bientot.",
            "",
            "Rien ne t'empêche de suivre les deux. Les meilleures bases mélangent souvent magie et machines.",
        ],
        shape="hexagon", size=2.0, icon="minecraft:compass")
    return c


def engrenages() -> Chapter:
    c = Chapter("engrenages", "soleil", f"{SOL}Les engrenages", "create:cogwheel",
                "Create : la rotation, les machines et l'automatisation.")
    c.q("andesite", f"{SOL}L'alliage d'andésite", 0, 0, [t_item("create:andesite_alloy", 8)],
        [r_item("create:andesite_alloy", 8), r_xp(20)],
        desc=[
            "&7&oDe l'andésite, un peu de fer, et le premier rouage du Soleil se met a tourner.",
            "",
            "L'alliage d'andésite est la base de presque toutes les machines de Create. Garde-en toujours sous la main.",
        ],
        shape="hexagon", size=2.0)
    c.q("arbre", "Arbres de transmission", 2, -1.5, [t_item("create:shaft", 8)], [r_item("create:shaft", 8)], deps=["andesite"],
        desc=["&7&oUn simple bâton de pierre... qui transporte la force d'un bout à l'autre de ta base."])
    c.q("rouages", "Rouages", 2, 1.5, [t_item("create:cogwheel", 4), t_item("create:large_cogwheel", 2)],
        [r_item("create:cogwheel", 4), r_xp(20)], deps=["andesite"],
        desc=["&7&oUn grand rouage fait tourner un petit plus vite. Un petit fait tourner un grand plus fort."])
    c.q("cle", "La clé de Create", 0, 2.5, [t_item("create:wrench")], [r_item("create:andesite_alloy", 4)], deps=["andesite"],
        desc=["&7&oTourne, démonte, ajuste. Le meilleur ami de l'ingénieur."])
    c.q("lunettes", "Lunettes d'ingénieur", 0, -2.5, [t_item("create:goggles")], [r_xp(20)], deps=["andesite"],
        desc=["&7&oAvec elles, tu vois la vitesse et la contrainte de chaque machine. Indispensables."])
    c.q("roue", "La roue à eau", 4, -2.5, [t_item("create:water_wheel")], [r_item("create:shaft", 8), r_xp(25)],
        deps=["arbre"], desc=["&7&oLa rivière travaille pour toi, jour et nuit, sans jamais se plaindre."])
    c.q("moulin", "Le moulin à vent", 6, -2.5, [t_item("create:windmill_bearing"), t_item("create:white_sail", 8)],
        [r_item("create:white_sail", 8), r_xp(30)], deps=["roue"], optional=True,
        desc=["&7&oLe vent, souffle du soleil. Plus il y a de voiles, plus ca tourne fort."])
    c.q("boitier", "Boîtier en andésite", 4, 0, [t_item("create:andesite_casing", 8)], [r_item("create:andesite_casing", 8)],
        deps=["arbre", "rouages"], desc=["&7&oDes planches, un alliage, et tes machines ont enfin un habit."])
    c.q("presse", "La presse mécanique", 6, -0.5, [t_item("create:mechanical_press")], [r_item("minecraft:iron_ingot", 8), r_xp(30)],
        deps=["boitier"], desc=["&7&oPose un lingot dessous, elle en fait une plaque. Tchac."])
    c.q("melangeur", "Bassin et mélangeur", 6, 1.5, [t_item("create:basin"), t_item("create:mechanical_mixer")],
        [r_item("create:andesite_alloy", 8), r_xp(30)], deps=["boitier"],
        desc=["&7&oUn bassin, un fouet géant, et la cuisine devient de l'industrie."])
    c.q("meule", "La meule", 4, 2.5, [t_item("create:millstone")], [r_item("minecraft:bone_meal", 16)], deps=["rouages"],
        desc=["&7&oElle réduit le gravier, les minerais et les fleurs en poudre. Patiente et infatigable."])
    c.q("ventilateur", "Le ventilateur", 8, -2, [t_item("create:encased_fan")], [r_item("minecraft:coal", 16), r_xp(25)],
        deps=["presse"], desc=["&7&oDerriere un feu, il cuit. Derrière de l'eau, il lave. Derrière de la lave, il fond."])
    c.q("tapis", "Tapis roulants", 8, 0, [t_item("create:belt_connector", 4), t_item("create:depot")],
        [r_item("create:belt_connector", 4), r_xp(25)], deps=["presse"],
        desc=["&7&oLes objets voyagent tout seuls. Toi, tu peux enfin t'asseoir."])
    c.q("perceuse", "Perceuse et scie", 8, 2, [t_item("create:mechanical_drill"), t_item("create:mechanical_saw")],
        [r_item("minecraft:iron_ingot", 8), r_xp(30)], deps=["melangeur"],
        desc=["&7&oPour creuser et couper sans lever le petit doigt."])
    c.q("fluides", "Tuyaux et pompes", 10, 2, [t_item("create:fluid_pipe", 8), t_item("create:mechanical_pump"), t_item("create:fluid_tank")],
        [r_item("create:fluid_pipe", 8), r_xp(30)], deps=["perceuse"], optional=True,
        desc=["&7&oL'eau, la lave, le miel... tout ce qui coule peut maintenant voyager."])
    c.q("laiton", f"{SOL}Le laiton", 10, 0, [t_item("create:brass_ingot", 4)], [r_table("butin_soleil"), r_xp(60)],
        deps=["melangeur", "tapis"], shape="hexagon", size=1.5,
        desc=[
            "&7&oCuivre et zinc fondus ensemble : la couleur du soleil couchant.",
            "",
            "Mélange du cuivre et du zinc dans un bassin chauffé (un brûleur à blaze sous le bassin).",
        ])
    c.q("tube", "Tubes électroniques", 12, -1.5, [t_item("create:electron_tube", 4)], [r_item("create:electron_tube", 2), r_xp(30)],
        deps=["laiton"], desc=["&7&oUne petite lueur rouge : la première étincelle d'intelligence de tes machines."])
    c.q("boitier_laiton", "Boîtier en laiton", 12, 1.5, [t_item("create:brass_casing", 8)], [r_item("create:brass_casing", 4), r_xp(30)],
        deps=["laiton"], desc=["&7&oDes machines plus fines, plus précises, plus... dorées."])
    c.q("mecanisme", f"{SOL}Le mécanisme de précision", 14, 0, [t_item("create:precision_mechanism")],
        [r_table("butin_soleil"), r_table("butin_soleil"), r_xp(100)], deps=["tube", "boitier_laiton"],
        shape="hexagon", size=2.0,
        desc=[
            "&7&oUne horloge du soleil, rouage après rouage, plaque après plaque.",
            "",
            "C'est la clé des machines avancées de Create. La suite de la Voie du Soleil t'attend.",
        ])
    return c


def empty(key: str, group: str, title: str, icon: str, subtitle: str, optional: bool = False) -> Chapter:
    c = Chapter(key, group, title, icon, subtitle, optional)
    c.q("bientot", "Bientot...", 0, 0, [t_check("Compris")], [r_xp(5)],
        desc=["&7&oCe chapitre se prépare encore. Reviens après une prochaine mise à jour du pack."],
        icon=icon, shape="hexagon", size=1.5)
    return c


def chapters() -> list[Chapter]:
    """Ordre des chapitres dans le livre. Le contenu des chapitres de mods est dans quetes_contenu.py."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import quetes_contenu as C

    me = sys.modules[__name__]
    return [
        # Equinoxe (commun)
        premiers_pas(),
        C.ferme_cuisine(me),
        C.stockage(me),
        C.colonies(me),
        C.exploration(me),
        C.boss(me),
        C.eternite(me),
        # Soleil (technologie)
        engrenages(),
        C.usines(me),
        C.rails(me),
        C.airs(me),
        C.mekanism(me),
        C.ae2(me),
        C.immersive(me),
        C.pneumaticcraft(me),
        C.energie(me),
        C.etoiles(me),
        # Lune (magie)
        C.ars_nouveau(me),
        C.botania(me),
        C.malum(me),
        C.forbidden(me),
        C.embers(me),
        C.hexerei(me),
    ]


def main(argv: list[str]):
    if not argv:
        print(__doc__)
        sys.exit(1)
    out = Path(argv[0])
    chaps = chapters()
    if len(argv) > 1:
        known = set(Path(argv[1]).read_text(encoding="utf-8").split())
        missing = sorted(i for i in USED_ITEMS if i not in known)
        if len(argv) > 2:  # fichier des entites et dimensions du pack
            known_ents = set(Path(argv[2]).read_text(encoding="utf-8").split())
            missing += sorted(f"[entite] {e}" for e in ENTITIES if e not in known_ents)
            missing += sorted(f"[dimension] {d}" for d in DIMS if d not in known_ents)
        if missing:
            raise SystemExit("introuvables dans le pack :\n  " + "\n  ".join(missing))
    errs = [e for c in chaps for e in check_format({"title": c.title, "subtitle": c.subtitle, "quests": c.quests}, c.key)]
    errs += [e for k, tb in TABLES.items() for e in check_format(tb["title"], k)]
    errs += [e for k, g in GROUPS for e in check_format(g, k)]
    if errs:
        raise SystemExit("texte mal formate pour FTB Quests :\n  " + "\n  ".join(errs))
    for c in chaps:
        c.layout()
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
        "title": f"{SOL}Eternal &9Craft",
        "version": 13,
    }
    (out / "data.snbt").write_text(snbt(data) + "\n", encoding="utf-8", newline="\n")
    groups = {"chapter_groups": [{"id": qid("group", k), "title": t} for k, t in GROUPS]}
    (out / "chapter_groups.snbt").write_text(snbt(groups) + "\n", encoding="utf-8", newline="\n")
    order: dict[str, int] = {}
    for c in chaps:
        n = order.get(c.group, 0)
        order[c.group] = n + 1
        (out / "chapters" / f"{c.key}.snbt").write_text(c.to_snbt(n), encoding="utf-8", newline="\n")
    for n, (key, t) in enumerate(TABLES.items()):
        d = dict(t, order_index=n)
        (out / "reward_tables" / f"{key}.snbt").write_text(snbt(d) + "\n", encoding="utf-8", newline="\n")
    nq = sum(len(c.quests) for c in chaps)
    print(f"quêtes : {len(chaps)} chapitres, {nq} quêtes, {len(TABLES)} tables de butin -> {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
