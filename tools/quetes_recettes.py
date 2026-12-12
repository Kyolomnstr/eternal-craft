"""Fabrique tools/quetes_recettes.json : les recettes des objets demandes par les lignes principales du livre.

python tools/quetes_recettes.py <export> <objets.json> <dossier des mods> <client.jar de Minecraft>
L'export vient d'un script KubeJS temporaire lance sur un serveur de test : {"r": {id: json}, "t": {tag: [objets]}}.
Le resultat est garde dans le depot : il ne faut relancer ceci que si les recettes du pack changent."""
import json
import re
import sys
import zipfile
from pathlib import Path

ETABLI = {"crafting_shaped", "crafting_shapeless", "minecraft:crafting_shaped", "minecraft:crafting_shapeless",
          "mekanism:mek_data", "sophisticatedbackpacks:backpack_upgrade", "botania:mana_upgrade", "kubejs:shaped", "kubejs:shapeless",
          "pneumaticcraft:crafting_shaped_pressurizable", "pneumaticcraft:compressor_upgrade_crafting",
          "sophisticatedstorage:storage_tier_upgrade", "the_bumblezone:container_shapeless_recipe_bz"}
MACHINES = {  # type de recette -> machine nommee dans le livre
    "create:mechanical_crafting": "create:mechanical_crafter", "create:mixing": "create:mechanical_mixer",
    "create:compacting": "create:mechanical_press", "create:pressing": "create:mechanical_press",
    "botania:mana_infusion": "botania:mana_pool", "botania:runic_altar": "botania:runic_altar",
    "botania:petal_apothecary": "botania:apothecary_default", "botania:elven_trade": "botania:alfheim_portal",
    "botania:terra_plate": "botania:terra_plate", "ars_nouveau:enchanting_apparatus": "ars_nouveau:enchanting_apparatus",
    "ars_nouveau:imbuement": "ars_nouveau:imbuement_chamber", "farmersdelight:cooking": "farmersdelight:cooking_pot",
    "mekanism:enriching": "mekanism:enrichment_chamber", "mekanism:combining": "mekanism:combiner",
    "powah:energizing": "powah:energizing_orb", "ad_astra:nasa_workbench": "ad_astra:nasa_workbench",
    "ae2:inscriber": "ae2:inscriber", "minecraft:smithing_transform": "minecraft:smithing_table",
    "immersiveengineering:blueprint": "immersiveengineering:workbench", "minecraft:blasting": "minecraft:blast_furnace",
    "minecraft:smelting": "minecraft:furnace"}
ENTREES = ("ingredients", "ingredient", "input", "reagent", "pedestalItems", "base", "addition", "template", "itemInput",
           "mainInput", "extraInput", "inputs")


def sortie(j):
    def f(x):
        if isinstance(x, str):
            return x, 1, False
        if isinstance(x, list):
            return f(x[0]) if x else (None, 1, False)
        if isinstance(x, dict):
            if "item" in x and isinstance(x["item"], str):
                return x["item"], x.get("count", 1), "nbt" in x or x.get("chance", 1) != 1
            if "id" in x:
                return x["id"], x.get("count", 1), "nbt" in x
        return None, 1, False
    return next((f(j[k]) for k in ("result", "results", "output", "item_output") if k in j), (None, 1, False))


def main(export, objets, mods, client):
    d = json.loads(Path(export).read_text(encoding="utf-8"))
    tags, voulus = d["t"], set(json.loads(Path(objets).read_text()))
    cles = {}
    for jar in sorted(Path(mods).glob("*.jar")) + [Path(client)]:
        with zipfile.ZipFile(jar) as z:
            for n in z.namelist():
                if re.fullmatch(r"assets/[^/]+/lang/en_us\.json", n):
                    try:
                        cles.update(json.loads(z.read(n).decode("utf-8-sig"), strict=False))
                    except ValueError:
                        pass

    def cle(o):
        ns, p = o.split(":", 1)
        return next((k for k in (f"item.{ns}.{p}".replace("/", "."), f"block.{ns}.{p}".replace("/", ".")) if k in cles), None)

    def ingredients(x, hote):
        """Liste plate d'objets ; None si un ingredient n'est pas un simple objet (liquide, NBT, gaz)."""
        if isinstance(x, list):
            if x and all(isinstance(y, dict) and ("item" in y or "tag" in y) for y in x) and hote == "choix":
                return ingredients(x[0], "")
            out = []
            for y in x:
                r = ingredients(y, "choix" if isinstance(y, list) else "")
                if r is None:
                    return None
                out += r
            return out
        if isinstance(x, str):
            return [x] if ":" in x else None
        if not isinstance(x, dict) or "fluid" in x or "fluidTag" in x or "nbt" in x:
            return None
        nb = x.get("count", x.get("amount", 1))
        if isinstance(x.get("item"), str):
            return [x["item"]] * nb
        if "tag" in x:
            tag = x["tag"] if ":" in x["tag"] else "minecraft:" + x["tag"]
            l = tags.get(x["tag"]) or tags.get(tag) or []
            l = [o for o in l if cle(o)]
            if not l:
                return None
            bout = tag.split(":", 1)[1].split("/")[-1]
            prefere = ("minecraft", mod, "create", "mekanism")
            o = min(l, key=lambda o: (next((n for n, m in enumerate(prefere) if o.startswith(m + ":")), 9), bout not in o, len(o)))
            if len(l) > 3:  # n'importe quel bois, petale, laine...
                varies.add((rid, o))
            return [o] * nb
        for k in ("ingredient", "base_ingredient", "item"):
            if k in x:
                r = ingredients(x[k], "")
                return r and r * nb
        return None

    paires, trouvees, varies = set(), {}, set()
    for rid, texte in d["r"].items():
        j = json.loads(texte)
        t = j.get("type")
        if t not in ETABLI and t not in MACHINES:
            continue
        o, nb, special = sortie(j)
        if not o or special:
            continue
        mod = o.split(":")[0]
        if "pattern" in j:
            l = []
            for ch in "".join(j["pattern"]).replace(" ", ""):
                r = ingredients(j["key"].get(ch), "choix") if ch in j["key"] else []
                if r is None:
                    l = None
                    break
                l += r[:1]
        elif t == "ae2:inscriber":
            l = ingredients([j["ingredients"][k] for k in ("top", "middle", "bottom") if k in j["ingredients"]], "")
        else:
            l = []
            for k in ENTREES:
                if k in j:
                    r = ingredients(j[k], "")
                    if r is None:
                        l = None
                        break
                    l += r
        if not l or o in l:
            continue
        if len(set(l)) == 1:
            paires.add((o, l[0]))
        if o in voulus:
            trouvees.setdefault(o, []).append((rid, t, nb, l))
    out = {}
    for o, rs in sorted(trouvees.items()):
        bons = []
        for rid, t, nb, l in rs:
            if len(set(l)) == 1 and ((l[0], o) in paires):  # bloc <-> lingot
                continue
            if t in ("minecraft:smelting", "minecraft:blasting") and (o.startswith("minecraft:") or "ore" in l[0].split(":")[1]):
                continue
            if not all(cle(x) for x in l):
                continue
            memo = rid.split(":")[0] != o.split(":")[0]
            bons.append(((t not in ETABLI, t == "minecraft:blasting", memo, len(set(l)), rid), t, nb, l, rid))
        if bons and cle(o):
            _, t, nb, l, rid = min(bons)
            uniq = {}
            for x in l:
                uniq[x] = uniq.get(x, 0) + 1
            e = {"k": cle(o), "i": [[x, n, cle(x)] + [1] * ((rid, x) in varies) for x, n in sorted(uniq.items(), key=lambda v: -v[1])]}
            if t in MACHINES and cle(MACHINES[t]):
                e["m"] = cle(MACHINES[t])
            if nb > 1:
                e["n"] = nb
            out[o] = e
    dest = Path(__file__).with_suffix(".json")
    dest.write_text("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v)}" for k, v in out.items()) + "\n}\n", encoding="utf-8", newline="\n")
    print(f"{len(out)} recettes pour {len(voulus)} objets")


if __name__ == "__main__":
    main(*sys.argv[1:])
