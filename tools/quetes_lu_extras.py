"""Complements de la Voie de la Lune (0.8.0) : collections facon ATM (glyphes, runes, fleurs, esprits,
herbes, etageres) et etapes de fin de chapitre. Ajoutes aux chapitres existants avec plus()."""

GLYPHES_FORMES = ["projectile", "touch", "self", "underfoot", "orbit"]
GLYPHES_AUGMENTS = ["accelerate", "amplify", "aoe", "dampen", "decelerate", "duration_down", "extend_time", "extract",
                    "fortune", "pierce", "randomize", "sensitive", "split"]
GLYPHES_EFFETS = [
    "animate_block", "blink", "bounce", "break", "cold_snap", "conjure_water", "craft", "crush", "cut", "delay", "dispel",
    "ender_inventory", "evaporate", "exchange", "explosion", "fangs", "fell", "firework", "flare", "freeze", "glide",
    "gravity", "grow", "gust", "harm", "harvest", "heal", "hex", "ignite", "infuse", "intangible", "interact",
    "invisibility", "launch", "leap", "light", "lightning", "linger", "name", "phantom_block", "pickup", "place_block",
    "pull", "redstone_signal", "rotate", "rune", "sense_magic", "slowfall", "smelt", "snare", "summon_decoy",
    "summon_steed", "summon_undead", "summon_vex", "summon_wolves", "toss", "wall", "wind_shear", "wither"]
GLYPHES_ELEMENTAL = [
    "arc_projectile", "homing_projectile", "propagator_arc", "propagator_homing", "spike", "spark", "discharge", "envenom",
    "poison_spores", "watery_grave", "bubble_shield", "conjure_terrain", "life_link", "phantom_grasp", "charm",
    "aerial_filter", "aquatic_filter", "fiery_filter", "insect_filter", "summon_filter", "undead_filter",
    "not_aerial_filter", "not_aquatic_filter", "not_fiery_filter", "not_insect_filter", "not_summon_filter",
    "not_undead_filter"]


def ars_plus(M, c):
    c.sec("Le grimoire complet", "The Complete Grimoire")
    c.a("formes", "Formes et augments", "Forms and Augments", "ars_nouveau:glyph_aoe", "glyphes", 2,
        "La forme dit où va le sort, l'augment dit comment.|Chaque glyphe s'écrit à la table du scribe avec de l'expérience et quelques ingrédients.",
        "The form says where the spell goes, the augment says how.|Each glyph is written at the scribe's table with experience and a few ingredients.")
    c.grid("formes", "g", [f"ars_nouveau:glyph_{g}" for g in GLYPHES_FORMES + GLYPHES_AUGMENTS], cols=6)
    c.a("effets", "La bibliothèque des effets", "The Library of Effects", "ars_nouveau:glyph_lightning", "formes", 2,
        "Foudre, gel, invocations, téléportation : plus de soixante effets à combiner.",
        "Lightning, frost, summons, teleportation: more than sixty effects to combine.")
    c.grid("effets", "g", [f"ars_nouveau:glyph_{g}" for g in GLYPHES_EFFETS], cols=10)
    c.a("glyphes_elem", "Les glyphes élémentaires", "Elemental Glyphs", "ars_elemental:glyph_arc_projectile", "elemental", 2,
        "Ars Elemental ajoute des projectiles à tête chercheuse, des filtres et des sorts d'école.",
        "Ars Elemental adds homing projectiles, filters and school spells.")
    c.grid("glyphes_elem", "g", [f"ars_elemental:glyph_{g}" for g in GLYPHES_ELEMENTAL], cols=9)
    c.a("focus", "Les focus des écoles", "School Foci", "ars_elemental:lesser_fire_focus", "elemental", 2,
        "Feu, eau, air, terre : un focus renforce les sorts de son école et protège de l'élément.",
        "Fire, water, air, earth: a focus strengthens its school's spells and protects from the element.")
    c.grid("focus", "f", ["ars_elemental:" + f for f in (
        "lesser_fire_focus", "lesser_water_focus", "lesser_air_focus", "lesser_earth_focus", "fire_focus", "water_focus",
        "air_focus", "earth_focus", "necrotic_focus", "base_bangle", "fire_bangle", "water_bangle", "air_bangle",
        "earth_bangle", "anima_bangle", "summon_bangle", "spell_mirror", "curio_bag")], cols=6)
    c.a("familiers", "Tous les familiers", "Every Familiar", "ars_nouveau:familiar_starbuncle", "familier", 2,
        "Un familier t'accompagne et améliore tes sorts. Chaque compagnon a le sien.",
        "A familiar follows you and improves your spells. Every companion has its own.")
    c.grid("familiers", "f", ["ars_nouveau:familiar_" + f for f in (
        "starbuncle", "wixie", "drygmy", "whirlisprig", "amethyst_golem", "bookwyrm")], cols=6)
    c.a("roue", "La roue du Starbuncle", "The Starbuncle Wheel", "ars_creo:starbuncle_wheel", "familier", 1,
        "Un Starbuncle qui court dans sa roue fait tourner les machines de Create.|Ars Creo relie la magie et les engrenages.",
        "A Starbuncle running in its wheel turns Create's machines.|Ars Creo links magic and gears.")
    c.a("maitre_glyphes", "Le maître des glyphes", "Master of Glyphs", M.t_check("Mon grimoire est complet", "My grimoire is complete"),
        ["effets", "glyphes_elem", "focus"], 4,
        "Aucun sort ne t'est étranger. Tu écris la magie comme d'autres écrivent des lettres.",
        "No spell is foreign to you. You write magic the way others write letters.")


FLEURS_GENERATRICES = ["endoflame", "hydroangeas", "thermalily", "gourmaryllis", "rosa_arcana", "munchdew", "entropinnyum",
                       "kekimurus", "narslimmus", "spectrolus", "dandelifeon", "rafflowsia", "shulk_me_not"]
FLEURS_UTILES = ["jaded_amaranthus", "bellethorn", "dreadthorn", "heisei_dream", "tigerseye", "orechid", "orechid_ignem",
                 "fallen_kanade", "exoflame", "agricarnation", "hopperhock", "clayconia", "daffomill", "vinculotus",
                 "spectranthemum", "bergamute", "solegnolia", "marimorphosis", "medumone", "pollidisiac", "rannuncarpus",
                 "tangleberrie", "labellia", "loonium", "hyacidus", "manastar", "bubbell"]


def botania_plus(M, c):
    c.sec("Le jardin complet", "The Complete Garden")
    c.a("generatrices", "Toutes les fleurs à mana", "Every Mana Flower", "botania:endoflame", "fleur", 2,
        "Chaque fleur génératrice a sa recette de mana : feu, eau, gâteau, explosions, lave...|Le lexique indique ce que chacune consomme.",
        "Every generating flower has its own mana recipe: fire, water, cake, explosions, lava...|The lexicon says what each one consumes.")
    c.grid("generatrices", "f", [f"botania:{f}" for f in FLEURS_GENERATRICES], cols=7)
    c.a("utiles", "Toutes les fleurs utiles", "Every Functional Flower", "botania:jaded_amaranthus", "bassin", 2,
        "Récolter, attirer, repousser, transformer : une fleur pour chaque corvée.",
        "Harvest, attract, repel, transform: a flower for every chore.")
    c.grid("utiles", "f", [f"botania:{f}" for f in FLEURS_UTILES], cols=9)
    c.a("runes_toutes", "Les seize runes", "The Sixteen Runes", "botania:rune_pride", "runes", 3,
        "Éléments, saisons, péchés et mana : l'autel runique en grave seize.",
        "Elements, seasons, sins and mana: the runic altar carves sixteen.")
    c.grid("runes_toutes", "r", [f"botania:rune_{r}" for r in (
        "water", "fire", "earth", "air", "spring", "summer", "autumn", "winter", "mana", "lust", "gluttony", "greed",
        "sloth", "wrath", "envy", "pride")], cols=8)
    c.a("maitre_botaniste", "Le maître botaniste", "Master Botanist", M.t_check("Toutes les fleurs poussent chez moi", "Every flower grows in my garden"),
        ["generatrices", "utiles", "runes_toutes", "gaia"], 4,
        "Ton jardin produit plus de mana qu'une forêt entière. Même les elfes viennent prendre des notes.",
        "Your garden makes more mana than a whole forest. Even the elves come to take notes.")


def malum_plus(M, c):
    c.sec("La collection d'âmes", "The Soul Collection")
    c.a("esprits_tous", "Les neuf esprits", "The Nine Spirits", "malum:sacred_spirit", "esprits", 2,
        "Chaque créature laisse un esprit différent selon sa nature : sacré, maléfique, aérien, terrestre...|La faux récolte les esprits des créatures que tu bats.",
        "Every creature leaves a different spirit according to its nature: sacred, wicked, aerial, earthen...|The scythe harvests the spirits of the creatures you defeat.")
    c.grid("esprits_tous", "e", ["malum:" + s for s in (
        "sacred_spirit", "wicked_spirit", "arcane_spirit", "eldritch_spirit", "aerial_spirit", "aqueous_spirit",
        "earthen_spirit", "infernal_spirit", "umbral_spirit")], cols=9)
    c.a("maitre_ames", "Le gardien des âmes", "Keeper of Souls", M.t_check("Je maîtrise les esprits", "I master the spirits"),
        ["esprits_tous", "ombre"], 4,
        "Les esprits t'obéissent. Certains disent qu'ils te murmurent des secrets la nuit.",
        "The spirits obey you. Some say they whisper secrets to you at night.")


def hexerei_plus(M, c):
    c.sec("Le jardin de la sorcière", "The Witch's Garden")
    c.a("mandragore", "La racine de mandragore", "Mandrake Root", "hexerei:mandrake_root", "herbes", 1,
        "Elle crie quand on l'arrache. Bouche-toi les oreilles.", "It screams when pulled out. Cover your ears.")
    c.a("belladone", "Les baies de belladone", "Belladonna Berries", "hexerei:belladonna_berries", "herbes", 1,
        "Belles et toxiques : à manier avec des gants.", "Beautiful and toxic: handle with gloves.")
    c.a("herbes_toutes", "Toutes les herbes séchées", "Every Dried Herb", "hexerei:dried_sage", "sechoir", 2,
        "Sauge, armoise, mandragore, belladone, patience : la réserve complète d'une sorcière.",
        "Sage, mugwort, mandrake, belladonna, yellow dock: a witch's complete stock.")
    c.grid("herbes_toutes", "h", ["hexerei:" + h for h in (
        "dried_sage", "dried_mugwort_leaves", "dried_mugwort_flowers", "dried_mandrake_flowers", "dried_belladonna_flowers",
        "dried_yellow_dock_leaves", "dried_yellow_dock_flowers", "sage_bundle", "dried_sage_bundle")], cols=5)
    c.a("grande_sorciere", "La grande sorcière", "The Great Witch", M.t_check("Mon grimoire d'herbes est complet", "My herb book is complete"),
        ["herbes_toutes", "balai", "sang"], 4,
        "Ton chaudron bouillonne nuit et jour. Les corbeaux viennent te saluer.",
        "Your cauldron bubbles night and day. The crows come to greet you.")


def enchant_plus(M, c):
    c.sec("Les collections de l'enchanteur", "The Enchanter's Collections")
    c.a("etageres_toutes", "Toutes les étagères", "Every Shelf", "apotheosis:draconic_endshelf", "lecture", 2,
        "Chaque étagère pousse l'enchantement dans une direction : puissance, savoir, stabilité.|Survole une étagère pour voir ce qu'elle apporte.",
        "Every shelf pushes enchanting in a direction: power, knowledge, stability.|Hover over a shelf to see what it brings.")
    c.grid("etageres_toutes", "e", ["apotheosis:" + e for e in (
        "stoneshelf", "beeshelf", "melonshelf", "sightshelf", "hellshelf", "glowing_hellshelf", "blazing_hellshelf",
        "infused_hellshelf", "seashelf", "heart_seashelf", "crystal_seashelf", "infused_seashelf", "deepshelf",
        "dormant_deepshelf", "echoing_deepshelf", "soul_touched_deepshelf", "echoing_sculkshelf",
        "soul_touched_sculkshelf", "endshelf", "pearl_endshelf", "draconic_endshelf",
        "treasure_shelf", "filtering_shelf")], cols=8)
    c.a("tomes_tous", "Tous les tomes", "Every Tome", "apotheosis:weapon_tome", "tome", 2,
        "Un tome par type d'objet : ils transportent les enchantements d'un objet à l'autre.",
        "A tome for every kind of item: they carry enchantments from one item to another.")
    c.grid("tomes_tous", "t", ["apotheosis:" + t for t in (
        "helmet_tome", "chestplate_tome", "leggings_tome", "boots_tome", "weapon_tome", "pickaxe_tome", "bow_tome",
        "fishing_tome", "other_tome", "scrap_tome", "improved_scrap_tome", "extraction_tome")], cols=6)
