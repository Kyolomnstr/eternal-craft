"""Le grand recueil : quetes « collectionne tout » facon ATM10 / AllTheMons.

Chaque palier a une quete centrale ; autour d'elle, une grille de petits carres optionnels, un par objet.
Les carres n'ont pas de titre : le jeu affiche le nom de l'objet dans la langue du joueur.
Armures : un carre par panoplie. Outils : un carre par materiau, l'epee a part (voir quetes_ensembles.py)."""

PIECES = ("helmet", "chestplate", "leggings", "boots")
OUTILS = ("sword", "pickaxe", "axe", "shovel", "hoe")


def panoplies(*prefixes):
    return [f"{p}_{x}" for p in prefixes for x in PIECES]


def outils(*prefixes, manque=None):
    """manque : {prefixe: {outil: id_de_remplacement ou None}} pour les sets incomplets."""
    manque = manque or {}
    out = []
    for p in prefixes:
        for x in OUTILS:
            alt = manque.get(p, {}).get(x, f"{p}_{x}")
            if alt:
                out.append(alt)
    return out


def intro(c, key, fr, en, icon, dfr, den):
    return c.a(key, fr, en, c.M.t_check("J'ai lu", "I've read it"), (), 0, dfr, den, icon=icon)


def armurerie(M):
    c = M.chap("armurerie", "equinoxe_recueil", "L'armurerie", "The Armory", "minecraft:iron_chestplate",
               "Toutes les armures du monde, palier par palier : une quête par armure complète.",
               "Every armor in the world, tier by tier: one quest per full set.")
    c.M = M
    c.sec("Palier I : les premières protections", "Tier I: First Protection")
    c.butin, c.choix = "forge_1", "choix_forge_1"
    intro(c, "intro", "Le mur des armures", "The Armor Wall", "minecraft:armor_stand",
          "Chaque armure complète a sa case.|Les petits carrés sont optionnels. Chaque pièce est retenue dès qu'elle passe dans ton inventaire, dans l'ordre que tu veux. La coche apparaît quand l'étape d'avant est faite.",
          "Every full set has its square.|The small squares are optional. Each piece is remembered as soon as it enters your inventory, in any order. The tick shows once the step before is done.")
    c.a("p1", "Cuir, mailles et fer", "Leather, Chain and Iron", "minecraft:iron_chestplate", "intro", 2,
        "Les armures du début : de quoi survivre à la première nuit.", "Early armor: enough to survive the first night.")
    c.grid("p1", "a1", panoplies("minecraft:leather", "minecraft:chainmail", "minecraft:iron", "minecraft:golden",
                                 "meadow:fur"), cols=4)
    c.a("p1_drole", "Les armures insolites", "Odd Armor", "create:cardboard_chestplate", "p1", 1,
        "Carton, pain d'épices... ça ne protège pas beaucoup, mais quel style.", "Cardboard, gingerbread... not much protection, but what style.", opt=True)
    c.grid("p1_drole", "a1d", panoplies("create:cardboard", "alexscaves:gingerbread"), cols=4)

    c.sec("Palier II : les métaux du monde", "Tier II: Metals of the World")
    c.butin, c.choix = "forge_2", "choix_forge_2"
    c.a("p2_tech", "Diamant et métaux d'usine", "Diamond and Factory Metals", "minecraft:diamond_chestplate", "p1", 2,
        "Le diamant, l'acier, l'osmium : la protection de quelqu'un qui s'installe pour de bon.",
        "Diamond, steel, osmium: the protection of someone settling in for good.")
    c.grid("p2_tech", "a2t", panoplies("minecraft:diamond", "mekanismtools:bronze", "mekanismtools:osmium",
                                       "immersiveengineering:armor_steel",
                                       "pneumaticcraft:compressed_iron", "galosphere:sterling", "alexscaves:diving"), cols=4)
    c.a("p2_mondes", "Les armures des autres mondes", "Armor from Other Worlds", "twilightforest:ironwood_chestplate", "p2_tech", 2,
        "Bois de fer, zanite, cloggrum : chaque dimension forge ses propres protections.",
        "Ironwood, zanite, cloggrum: every dimension forges its own protection.")
    c.grid("p2_mondes", "a2m", panoplies("twilightforest:ironwood", "twilightforest:steeleaf", "twilightforest:arctic",
                                         "twilightforest:yeti", "aether:zanite", "deep_aether:skyjade", "deep_aether:stratus",
                                         "undergarden:cloggrum", "undergarden:froststeel"), cols=4)
    c.a("p2_magie", "Les tenues enchantées", "Enchanted Outfits", "botania:manasteel_chestplate", "p2_tech", 2,
        "Acier de mana, tissu de mana, chapeau de sorcière : la magie se porte aussi.",
        "Manasteel, manaweave, witch hat: magic can be worn too.")
    c.grid("p2_magie", "a2g", panoplies("botania:manasteel", "botania:manaweave") + ["hexerei:witch_helmet", "hexerei:witch_chestplate", "hexerei:witch_boots"], cols=4)

    c.sec("Palier III : les forges légendaires", "Tier III: Legendary Forges")
    c.butin, c.choix = "forge_3", "choix_forge_3"
    c.a("p3_tech", "Netherite et alliages raffinés", "Netherite and Refined Alloys", "minecraft:netherite_chestplate", "p2_tech", 3,
        "Ce qu'il y a de plus solide sans quitter l'Overworld... ou presque.", "The toughest you can get without leaving the Overworld... almost.")
    c.grid("p3_tech", "a3t", panoplies("minecraft:netherite", "mekanismtools:refined_glowstone", "mekanismtools:refined_obsidian",
                                       "pneumaticcraft:pneumatic", "immersiveengineering:armor_faraday",
                                       "aquaculture:neptunium", "aquamirae:terrible"), cols=4)
    c.a("p3_mondes", "Les trophées des dimensions", "Dimensional Trophies", "twilightforest:fiery_chestplate", "p2_mondes", 3,
        "Feu de l'Hydre, métal des chevaliers, gravitite, armure du Warden : chacune raconte un combat.",
        "Hydra fire, knightmetal, gravitite, Warden armor: each one tells of a fight.")
    c.grid("p3_mondes", "a3m", panoplies("twilightforest:fiery", "twilightforest:knightmetal", "aether:gravitite",
                                         "aether:obsidian", "aether:neptune", "aether:phoenix", "aether:valkyrie",
                                         "deep_aether:stormforged", "undergarden:utherium", "deeperdarker:resonarium",
                                         "deeperdarker:warden", "enlightened_end:adamantite_armor"), cols=4)
    c.a("p3_magie", "Les armures des arcanes", "Arcane Armor", "malum:soul_stained_steel_chestplate", "p2_magie", 3,
        "Acier de terre, acier d'âme, Draco Arcanus : des armures qui ont une volonté.",
        "Terrasteel, soul-stained steel, Draco Arcanus: armor with a will of its own.")
    c.grid("p3_magie", "a3g", panoplies("botania:terrasteel", "botania:elementium", "malum:soul_stained_steel",
                                        "malum:malignant_stronghold", "forbidden_arcanus:tyr",
                                        "forbidden_arcanus:mortem", "forbidden_arcanus:draco_arcanus", "sons_of_sins:remnant",
                                        "savage_and_ravage:griefer") + [
        "malum:soul_hunter_cloak", "malum:soul_hunter_robe", "malum:soul_hunter_leggings", "malum:soul_hunter_boots"], cols=4)

    c.sec("Palier IV : Terramity", "Tier IV: Terramity")
    c.butin, c.choix = "forge_4", "choix_forge_4"
    c.a("p4_gemmes", "Les armures de gemmes", "Gem Armor", "terramity:ruby_armor_chestplate", "p3_tech", 3,
        "Rubis, saphir, topaze, iridium : la première marche de Terramity.", "Ruby, sapphire, topaz, iridium: Terramity's first step.")
    c.grid("p4_gemmes", "a4g", panoplies("terramity:ruby_armor", "terramity:sapphire_armor", "terramity:topaz_armor",
                                         "terramity:iridium_armor", "terramity:onyx_armor", "terramity:dimlite",
                                         ) + ["terramity:conductite_scouter_helmet", "terramity:conductite_armor_chestplate",
                                              "terramity:conductite_armor_leggings", "terramity:conductite_armor_boots"], cols=4)
    c.a("p4_alliages", "Les armures d'alliage", "Alloy Armor", "terramity:cosmilite_armor_chestplate", "p4_gemmes", 3,
        "Cosmilite, hellspec, nyxium : des métaux venus d'au-delà des étoiles.", "Cosmilite, hellspec, nyxium: metals from beyond the stars.")
    c.grid("p4_alliages", "a4a", panoplies("terramity:cosmilite_armor", "terramity:hellspec", "terramity:nyxium_knight",
                                           "terramity:reverium_paladin", "terramity:virentium_armor", "terramity:void_mage",
                                           "terramity:exodium_warlock", "terramity:conjuror", "terramity:evil_king_armor"), cols=4)
    c.a("fin", "Le gardien de l'armurerie", "Keeper of the Armory", M.t_check("Mon armurerie est pleine", "My armory is full"),
        ["p3_mondes", "p3_magie", "p4_alliages"], 4,
        "Des dizaines de mannequins, chacun dans une armure différente. Il ne manque plus qu'une salle assez grande.",
        "Dozens of armor stands, each in a different set. All that's missing is a big enough hall.")
    return c


def arsenal(M):
    c = M.chap("arsenal", "equinoxe_recueil", "L'arsenal", "The Arsenal", "minecraft:diamond_pickaxe",
               "Pour chaque matériau : une case pour l'épée, et une case pour les outils.",
               "For every material: one square for the sword, and one for the tools.")
    c.M = M
    c.sec("Palier I : l'âge de pierre et de fer", "Tier I: Stone and Iron")
    c.butin, c.choix = "forge_1", "choix_forge_1"
    intro(c, "intro", "Le râtelier", "The Tool Rack", "minecraft:crafting_table",
          "L'épée a sa case. Pioche, hache, pelle et houe partagent la leur.|Les petits carrés sont optionnels. Chaque outil est retenu dès qu'il passe dans ton inventaire, dans l'ordre que tu veux. La coche apparaît quand l'étape d'avant est faite.",
          "The sword has its own square. Pickaxe, axe, shovel and hoe share one.|The small squares are optional. Each tool is remembered as soon as it enters your inventory, in any order. The tick shows once the step before is done.")
    c.a("p1", "Les premiers outils", "First Tools", "minecraft:iron_pickaxe", "intro", 2,
        "Bois, pierre, fer, or : la base de toute aventure.", "Wood, stone, iron, gold: the base of every adventure.")
    c.grid("p1", "o1", outils("minecraft:wooden", "minecraft:stone", "minecraft:iron", "minecraft:golden",
                              "aether:skyroot", "aether:holystone", "embers:lead", "embers:silver", "mekanismtools:bronze",
                              "ae2:certus_quartz", "ae2:nether_quartz", "ae2:fluix",
                              "undergarden:cloggrum"), cols=6)
    c.sec("Palier II : les bons matériaux", "Tier II: Good Materials")
    c.butin, c.choix = "forge_2", "choix_forge_2"
    c.a("p2", "Diamant et métaux rares", "Diamond and Rare Metals", "minecraft:diamond_pickaxe", "p1", 2,
        "Les outils qui durent : on commence à creuser sérieusement.", "Tools that last: time to dig for real.")
    c.grid("p2", "o2", outils("minecraft:diamond", "mekanismtools:osmium", "twilightforest:ironwood",
                              "twilightforest:steeleaf", "aether:zanite", "deep_aether:skyjade", "deep_aether:stratus",
                              "botania:manasteel", "undergarden:froststeel", "embers:dawnstone",
                              "sons_of_sins:flesh", "sons_of_sins:osseous",
                              manque={"botania:manasteel": {"pickaxe": "botania:manasteel_pick"}}), cols=6)
    c.sec("Palier III : les armes de légende", "Tier III: Legendary Weapons")
    c.butin, c.choix = "forge_3", "choix_forge_3"
    c.a("p3", "Les outils de légende", "Legendary Tools", "minecraft:netherite_pickaxe", "p2", 3,
        "Netherite, gravitite, acier d'âme, outils du Warden : chacun a coûté une aventure.",
        "Netherite, gravitite, soul-stained steel, Warden tools: each one cost an adventure.")
    c.grid("p3", "o3", outils("minecraft:netherite", "mekanismtools:refined_glowstone", "mekanismtools:refined_obsidian",
                              "aether:gravitite", "aether:valkyrie", "lost_aether_content:phoenix", "botania:elementium",
                              "malum:soul_stained_steel", "undergarden:utherium", "undergarden:forgotten",
                              "deeperdarker:resonarium", "deeperdarker:warden", "forbidden_arcanus:reinforced_deorum",
                              "forbidden_arcanus:draco_arcanus", "aquaculture:neptunium", "enlightened_end:adamantite",
                              "nourished_nether:necronium", "sons_of_sins:sinful",
                              manque={"aether:valkyrie": {"sword": "aether:valkyrie_lance"},
                                      "botania:elementium": {"pickaxe": "botania:elementium_pickaxe"}}), cols=6)
    c.sec("Palier IV : Terramity", "Tier IV: Terramity")
    c.butin, c.choix = "forge_4", "choix_forge_4"
    c.a("p4", "L'arsenal de Terramity", "Terramity's Arsenal", "terramity:ruby_pickaxe", "p3", 3,
        "Des gemmes aux alliages du vide : la collection la plus longue du recueil.",
        "From gems to void alloys: the longest collection in the book.")
    c.grid("p4", "o4", outils("terramity:ruby", "terramity:sapphire", "terramity:topaz", "terramity:iridium",
                              "terramity:onyx", "terramity:dimlite", "terramity:conductite", "terramity:cosmilite",
                              "terramity:hellspec", "terramity:nyxium", "terramity:reverium", "terramity:virentium",
                              "terramity:void", "terramity:exodium",
                              manque={"terramity:nyxium": {"sword": None}, "terramity:exodium": {"axe": None}}), cols=6)
    c.a("fin", "Le maître d'armes", "Master at Arms", M.t_check("Mon râtelier est plein", "My tool rack is full"), "p4", 4,
        "Un outil pour chaque matériau du monde. Aucun bloc ne te résiste.", "A tool for every material in the world. No block can resist you.")
    return c


def herbier(M):
    c = M.chap("herbier", "equinoxe_recueil", "L'herbier", "The Herbarium", "minecraft:poppy",
               "Toutes les fleurs du monde, des prairies d'Overworld aux jardins mystiques.",
               "Every flower in the world, from Overworld meadows to mystical gardens.")
    c.M = M
    c.butin, c.choix = "butin_jardin", "choix_recueil"
    c.sec("Les fleurs du monde", "Flowers of the World")
    intro(c, "intro", "Un herbier à remplir", "A Herbarium to Fill", "minecraft:book",
          "Une fleur par case. Certaines ne poussent que dans un seul biome.|La carte de Xaero et le livre de Biomes O' Plenty aident à trouver les biomes rares.",
          "One flower per square. Some grow in a single biome only.|Xaero's map and the Biomes O' Plenty book help find the rare biomes.")
    c.a("vanille", "Les fleurs des prairies", "Meadow Flowers", "minecraft:cornflower", "intro", 2,
        "Les fleurs de toujours, de la plaine à la jungle.", "The flowers of always, from plains to jungle.")
    c.grid("vanille", "f", ["minecraft:" + f for f in (
        "dandelion", "poppy", "blue_orchid", "allium", "azure_bluet", "red_tulip", "orange_tulip", "white_tulip", "pink_tulip",
        "oxeye_daisy", "cornflower", "lily_of_the_valley", "sunflower", "lilac", "rose_bush", "peony", "pink_petals",
        "spore_blossom", "torchflower", "pitcher_plant", "wither_rose")], cols=7)
    c.sec("Les fleurs des biomes", "Biome Flowers")
    c.a("bop", "Les fleurs de Biomes O' Plenty", "Biomes O' Plenty Flowers", "biomesoplenty:pink_hibiscus", "vanille", 2,
        "Lavande, hibiscus, iris glacé : chaque nouveau biome a sa fleur.", "Lavender, hibiscus, icy iris: every new biome has its flower.")
    c.grid("bop", "f", ["biomesoplenty:" + f for f in (
        "rose", "violet", "lavender", "white_lavender", "tall_lavender", "tall_white_lavender", "pink_daffodil",
        "pink_hibiscus", "orange_cosmos", "blue_hydrangea", "goldenrod", "wildflower", "icy_iris", "glowflower",
        "wilted_lily", "waterlily", "burning_blossom", "endbloom")], cols=6)
    c.sec("Les fleurs mystiques", "Mystical Flowers")
    c.a("mystiques", "Les seize fleurs mystiques", "The Sixteen Mystical Flowers", "botania:purple_mystical_flower", "vanille", 2,
        "Une fleur par couleur, qui brille doucement la nuit. Leurs pétales nourrissent toute la magie de Botania.",
        "One flower per colour, glowing softly at night. Their petals feed all of Botania's magic.")
    c.grid("mystiques", "f", [f"botania:{x}_mystical_flower" for x in (
        "white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray", "light_gray", "cyan", "purple",
        "blue", "brown", "green", "red", "black")], cols=8)
    c.a("fin", "Le jardin complet", "The Complete Garden", M.t_check("Mon jardin a toutes les fleurs", "My garden has every flower"),
        ["bop", "mystiques"], 4,
        "Un jardin où chaque fleur du monde a sa place. Les abeilles n'en reviennent pas.",
        "A garden where every flower in the world has its place. The bees can't believe it.")
    return c


def poissons(M):
    c = M.chap("aquarium", "equinoxe_recueil", "L'aquarium", "The Aquarium", "aquaculture:arapaima",
               "Tous les poissons des rivières, des mers et des profondeurs.",
               "Every fish of the rivers, seas and depths.")
    c.M = M
    c.sec("Les eaux connues", "Known Waters")
    intro(c, "intro", "Un carnet de pêche", "A Fishing Log", "minecraft:fishing_rod",
          "Chaque poisson a son milieu : rivière, océan, marais, jungle, désert.|Aquaculture ajoute des poissons selon le biome où tu pêches.",
          "Every fish has its home: river, ocean, swamp, jungle, desert.|Aquaculture adds fish depending on the biome you fish in.")
    c.a("vanille", "Les poissons de toujours", "The Usual Fish", "minecraft:cod", "intro", 2,
        "Morue, saumon, poisson-globe et poisson tropical.", "Cod, salmon, pufferfish and tropical fish.")
    c.grid("vanille", "p", ["minecraft:cod", "minecraft:salmon", "minecraft:tropical_fish", "minecraft:pufferfish"], cols=4)
    c.sec("Aquaculture", "Aquaculture")
    c.a("aquaculture", "Les poissons d'Aquaculture", "Aquaculture Fish", "aquaculture:tuna", "vanille", 2,
        "Du thon au piranha, une pêche par biome.", "From tuna to piranha, a catch for every biome.")
    c.grid("aquaculture", "p", ["aquaculture:" + f for f in (
        "atlantic_cod", "atlantic_halibut", "atlantic_herring", "pacific_halibut", "pink_salmon", "pollock", "blackfish",
        "red_grouper", "tuna", "bluegill", "brown_trout", "rainbow_trout", "carp", "catfish", "gar", "minnow", "muskellunge",
        "perch", "smallmouth_bass", "arapaima", "piranha", "tambaqui", "bayad", "boulti", "capitaine", "synodontis",
        "brown_shrooma", "red_shrooma", "goldfish", "jellyfish")], cols=6)
    c.sec("Les espèces rares", "Rare Species")
    c.a("rares", "Les poissons étranges", "Strange Fish", "alexsmobs:blobfish", "vanille", 2,
        "Poisson-lune des profondeurs, morue cosmique, poisson volant : les eaux cachent des bizarreries.",
        "Deep-sea blobfish, cosmic cod, flying fish: the waters hide oddities.")
    c.grid("rares", "p", ["upgrade_aquatic:pike", "upgrade_aquatic:perch", "upgrade_aquatic:lionfish", "alexsmobs:blobfish",
                          "alexsmobs:flying_fish", "alexsmobs:raw_catfish", "alexsmobs:cosmic_cod"], cols=4)
    c.a("fin", "Le grand pêcheur", "The Great Angler", M.t_check("J'ai pêché toutes les espèces", "I've caught every species"),
        ["aquaculture", "rares"], 4,
        "Ton carnet de pêche est plein. Les poissons commencent à te reconnaître.", "Your fishing log is full. The fish are starting to recognise you.")
    return c


def table(M):
    c = M.chap("grande_table", "equinoxe_recueil", "La grande table", "The Great Table", "farmersdelight:roast_chicken_block",
               "Tous les plats de Farmer's Delight, de la soupe au festin.",
               "Every Farmer's Delight dish, from soup to feast.")
    c.M = M
    c.sec("Les plats du jour", "Daily Dishes")
    intro(c, "intro", "Le livre de recettes", "The Recipe Book", "farmersdelight:cooking_pot",
          "Un plat par case : la marmite, la poêle et la planche à découper font presque tout.|JEI montre la recette de chaque plat.",
          "One dish per square: the cooking pot, the skillet and the cutting board do almost everything.|JEI shows every dish's recipe.")
    c.a("soupes", "Soupes et ragoûts", "Soups and Stews", "farmersdelight:vegetable_soup", "intro", 2,
        "Ce qui réchauffe après une longue journée.", "What warms you up after a long day.")
    c.grid("soupes", "s", ["farmersdelight:" + f for f in (
        "beef_stew", "chicken_soup", "vegetable_soup", "fish_stew", "baked_cod_stew", "pumpkin_soup", "noodle_soup",
        "onion_soup", "bone_broth")], cols=5)
    c.a("plats", "Les plats", "Main Dishes", "farmersdelight:steak_and_potatoes", "soupes", 2,
        "Pâtes, riz, grillades : de quoi nourrir toute une équipe.", "Pasta, rice, grills: enough to feed a whole team.")
    c.grid("plats", "p", ["farmersdelight:" + f for f in (
        "fried_rice", "mushroom_rice", "pasta_with_meatballs", "pasta_with_mutton_chop", "squid_ink_pasta", "vegetable_noodles",
        "ratatouille", "steak_and_potatoes", "roasted_mutton_chops", "grilled_salmon", "bacon_and_eggs", "stuffed_potato",
        "cabbage_rolls", "dumplings")], cols=5)
    c.a("mains", "Sandwichs et rouleaux", "Sandwiches and Rolls", "farmersdelight:hamburger", "soupes", 2,
        "À emporter en expédition.", "To take on expeditions.")
    c.grid("mains", "m", ["farmersdelight:" + f for f in (
        "hamburger", "bacon_sandwich", "chicken_sandwich", "egg_sandwich", "mutton_wrap", "barbecue_stick", "kelp_roll",
        "salmon_roll", "cod_roll")], cols=5)
    c.sec("Douceurs et festins", "Treats and Feasts")
    c.a("desserts", "Desserts et boissons", "Desserts and Drinks", "farmersdelight:chocolate_pie", "plats", 2,
        "Une part de tarte et un chocolat chaud : la vraie récompense.", "A slice of pie and a hot cocoa: the real reward.")
    c.grid("desserts", "d", ["farmersdelight:" + f for f in (
        "apple_pie", "chocolate_pie", "sweet_berry_cheesecake", "honey_cookie", "sweet_berry_cookie", "glow_berry_custard",
        "melon_popsicle", "fruit_salad", "mixed_salad", "nether_salad", "hot_cocoa", "apple_cider", "melon_juice")], cols=5)
    c.a("festins", "Les festins", "Feasts", "farmersdelight:honey_glazed_ham_block", "plats", 3,
        "Des plats à poser sur la table, à partager en plusieurs parts.", "Dishes to set on the table and share in several servings.")
    c.grid("festins", "f", ["farmersdelight:" + f for f in (
        "roast_chicken_block", "honey_glazed_ham_block", "shepherds_pie_block", "stuffed_pumpkin_block",
        "rice_roll_medley_block")], cols=5)
    c.a("fin", "Le grand banquet", "The Grand Banquet", M.t_check("J'ai cuisiné tous les plats", "I cooked every dish"),
        ["desserts", "festins", "mains"], 4,
        "Une table si longue qu'il faut crier pour se passer le sel.", "A table so long you have to shout to pass the salt.")
    return c


def discotheque(M):
    c = M.chap("discotheque", "equinoxe_recueil", "La discothèque", "The Record Collection", "minecraft:jukebox",
               "Tous les disques de musique, ceux de toujours et ceux des autres mondes.",
               "Every music disc, the classics and those from other worlds.")
    c.M = M
    c.butin, c.choix = "butin_musique", "choix_recueil"
    c.sec("Les classiques", "The Classics")
    intro(c, "intro", "Le juke-box", "The Jukebox", "minecraft:jukebox",
          "Les disques se trouvent dans les coffres des structures, ou quand un squelette tue un creeper.|Les disques des mods se trouvent dans leurs donjons et leurs dimensions.",
          "Discs are found in structure chests, or when a skeleton kills a creeper.|Modded discs are found in their dungeons and dimensions.")
    c.a("vanille", "Les disques d'Overworld", "Overworld Discs", "minecraft:music_disc_cat", "intro", 2,
        "Treize morceaux, et quelques autres cachés très loin.", "Thirteen tracks, and a few more hidden very far away.")
    c.grid("vanille", "d", ["minecraft:music_disc_" + f for f in (
        "13", "cat", "blocks", "chirp", "far", "mall", "mellohi", "stal", "strad", "ward", "11", "wait", "otherside", "5",
        "pigstep", "relic")], cols=8)
    c.sec("Les disques des autres mondes", "Discs from Other Worlds")
    c.a("mods", "La musique des aventures", "Adventure Music", "aether:music_disc_aether_tune", "vanille", 3,
        "Aether, grottes d'Alex, Ars Nouveau, Malum : chaque monde a sa bande-son.",
        "Aether, Alex's Caves, Ars Nouveau, Malum: every world has its soundtrack.")
    c.grid("mods", "d", [
        "aether:music_disc_aether_tune", "aether:music_disc_ascending_dawn", "aether:music_disc_chinchilla",
        "aether:music_disc_high", "aether:music_disc_klepto", "aether:music_disc_sliders_wrath",
        "deep_aether:music_disc_a_morning_wish", "deep_aether:music_disc_above_the_rain", "deep_aether:music_disc_atta",
        "deep_aether:music_disc_cyclone", "deep_aether:music_disc_faent", "deep_aether:music_disc_himininn",
        "deep_aether:music_disc_nabooru", "lost_aether_content:music_disc_legacy",
        "lost_aether_content:music_disc_sovereign_of_the_skies", "alexscaves:music_disc_fusion", "alexscaves:music_disc_tasty",
        "alexsmobs:music_disc_daze", "alexsmobs:music_disc_thime", "aquamirae:music_disc_forsaken_drownage",
        "aquamirae:music_disc_horizon", "ars_nouveau:music_disc_aria_biblio", "ars_nouveau:music_disc_firel_the_wild_hunt",
        "ars_nouveau:music_disc_thistle_the_sound_of_glass", "malum:music_disc_aesthetica", "malum:music_disc_arcane_elegy",
        "embers:music_disc_7f_patterns", "biomesoplenty:music_disc_wanderer", "ecologics:music_disc_coconut",
        "endergetic:music_disc_kilobyte", "enlightened_end:sprog_music_disc", "berry_good:music_disc_fox",
        "conjurer_illager:music_disc_delve_deeper"], cols=8)
    c.a("fin", "Le mélomane", "The Music Lover", M.t_check("J'ai tous les disques", "I have every disc"), "mods", 4,
        "Une discothèque complète. Le juke-box ne s'arrête plus.", "A complete record collection. The jukebox never stops.")
    return c


def trophees(M):
    c = M.chap("trophees", "equinoxe_recueil", "La salle des trophées", "The Trophy Hall", "twilightforest:hydra_trophy",
               "Les trophées et les reliques des grands combats, à exposer.",
               "Trophies and relics of great fights, to put on display.")
    c.M = M
    c.butin, c.choix = "butin_chasse_rare", "choix_recueil"
    c.sec("Les trophées du Crépuscule", "Twilight Trophies")
    intro(c, "intro", "Un mur à décorer", "A Wall to Decorate", "minecraft:item_frame",
          "Chaque boss de la Forêt du Crépuscule laisse un trophée.|On peut les poser au mur ou au sol, comme des têtes.",
          "Every Twilight Forest boss leaves a trophy.|They can be placed on walls or floors, like heads.")
    c.a("crepuscule", "Les trophées des boss", "Boss Trophies", "twilightforest:naga_trophy", "intro", 3,
        "La Naga, la Liche, l'Hydre... et les autres.", "The Naga, the Lich, the Hydra... and the others.")
    c.grid("crepuscule", "t", ["twilightforest:" + f for f in (
        "naga_trophy", "lich_trophy", "minoshroom_trophy", "hydra_trophy", "knight_phantom_trophy", "ur_ghast_trophy",
        "alpha_yeti_trophy", "snow_queen_trophy", "quest_ram_trophy")], cols=5)
    c.sec("Les reliques", "Relics")
    c.a("reliques", "Les reliques des boss", "Boss Relics", "minecraft:nether_star", "intro", 3,
        "Ce qu'il reste des plus grands combats du monde.", "What remains of the world's greatest fights.")
    c.grid("reliques", "r", ["minecraft:nether_star", "minecraft:dragon_egg", "minecraft:dragon_head", "minecraft:elytra",
                             "minecraft:heart_of_the_sea", "minecraft:echo_shard", "minecraft:totem_of_undying",
                             "minecraft:wither_skeleton_skull", "minecraft:trident", "minecraft:enchanted_golden_apple",
                             "nethersdelight:hoglin_trophy"], cols=6)
    c.a("fin", "La salle d'honneur", "The Hall of Honor", M.t_check("Ma salle des trophées est pleine", "My trophy hall is full"),
        ["crepuscule", "reliques"], 4,
        "Chaque trophée raconte une histoire. Les visiteurs ne savent plus où regarder.",
        "Every trophy tells a story. Visitors don't know where to look.")
    return c


# ------------------------------------------------------------------ 0.8.1 : potager, arboretum, rucher
def potager(M):
    c = M.chap("potager", "equinoxe_recueil", "Le potager", "The Vegetable Garden", "minecraft:carrot",
               "Toutes les cultures du monde, du blé de toujours aux fruits des autres mondes.",
               "Every crop in the world, from good old wheat to fruit from other worlds.")
    c.M = M
    c.butin, c.choix = "butin_jardin", "choix_recueil"
    c.sec("Palier I : le potager de toujours", "Tier I: The Classic Garden")
    intro(c, "intro", "Un potager à remplir", "A Garden to Fill", "minecraft:wooden_hoe",
          "Une récolte par case. Beaucoup de graines se trouvent en cassant de l'herbe ou des plantes sauvages.|Les cultures sauvages (choux, tomates, oignons, orge...) poussent dans la nature : casse-les pour avoir leurs graines.",
          "One harvest per square. Many seeds drop from grass or wild plants.|Wild crops (cabbages, tomatoes, onions, barley...) grow in the wild: break them to get their seeds.")
    c.a("vanille", "Les récoltes de toujours", "Classic Harvests", "minecraft:wheat", "intro", 2,
        "Blé, carottes, pommes de terre : le début de toute ferme.", "Wheat, carrots, potatoes: where every farm begins.")
    c.grid("vanille", "c", ["minecraft:" + f for f in (
        "wheat", "carrot", "potato", "beetroot", "pumpkin", "melon_slice", "sugar_cane", "cocoa_beans", "sweet_berries",
        "glow_berries", "bamboo", "cactus", "kelp", "nether_wart", "chorus_fruit", "torchflower", "pitcher_plant", "apple")], cols=6)
    c.sec("Palier II : les cultures de la ferme", "Tier II: Farm Crops")
    c.a("ferme", "Les cultures de la ferme", "Farm Crops", "farmersdelight:tomato", "vanille", 2,
        "Choux, tomates, riz, orge, salade, maïs : de quoi cuisiner pour une armée.",
        "Cabbages, tomatoes, rice, barley, lettuce, corn: enough to cook for an army.")
    c.grid("ferme", "c", [
        "farmersdelight:cabbage", "farmersdelight:tomato", "farmersdelight:onion", "farmersdelight:rice",
        "farm_and_charm:barley", "farm_and_charm:oat", "farm_and_charm:lettuce", "farm_and_charm:corn",
        "farm_and_charm:strawberry", "farm_and_charm:tomato", "farm_and_charm:onion", "hauntedharvest:corn",
        "supplementaries:flax", "brewery:hops", "neapolitan:strawberries", "neapolitan:white_strawberries",
        "neapolitan:vanilla_pods", "neapolitan:banana_bunch", "neapolitan:mint_leaves", "neapolitan:adzuki_beans"], cols=6)
    c.a("vignes", "Les vignes et les infusions", "Vines and Infusions", "vinery:red_grape", "ferme", 2,
        "Un raisin par climat, des feuilles de thé et du café : la cave et la théière se remplissent.",
        "One grape per climate, tea leaves and coffee: the cellar and the teapot fill up.")
    c.grid("vignes", "c", [
        "vinery:red_grape", "vinery:white_grape", "vinery:jungle_grapes_red", "vinery:jungle_grapes_white",
        "vinery:savanna_grapes_red", "vinery:savanna_grapes_white", "vinery:taiga_grapes_red", "vinery:taiga_grapes_white",
        "herbalbrews:coffee_beans", "herbalbrews:green_tea_leaf", "herbalbrews:rooibos_leaf", "herbalbrews:yerba_mate_leaf",
        "herbalbrews:lavender", "herbalbrews:hibiscus"], cols=4)
    c.sec("Palier III : les fruits des biomes", "Tier III: Biome Fruits")
    c.a("biomes", "Les fruits des biomes", "Biome Fruits", "atmospheric:passion_fruit", "ferme", 2,
        "Fruits de la passion, figues de barbarie, noix de coco : il faut voyager pour les goûter.",
        "Passion fruit, prickly pears, coconuts: you have to travel to taste them.")
    c.grid("biomes", "c", [
        "atmospheric:passion_fruit", "atmospheric:yucca_fruit", "atmospheric:aloe_kernels", "atmospheric:currant",
        "atmospheric:dragon_fruit", "ecologics:prickly_pear", "ecologics:coconut", "ecologics:walnut",
        "upgrade_aquatic:mulberry", "alexscaves:pine_nuts", "hexerei:mandrake_root", "hexerei:belladonna_berries",
        "hexerei:sage", "hexerei:mugwort_leaves", "hexerei:yellow_dock_leaves"], cols=5)
    c.sec("Palier IV : les cultures des autres mondes", "Tier IV: Crops from Other Worlds")
    c.a("mondes", "Les cultures des autres mondes", "Crops from Other Worlds", "undergarden:gloomgourd", "biomes", 3,
        "Le Nether, l'Undergarden, l'Aether, la Forêt du Crépuscule : même là-bas, quelque chose pousse.",
        "The Nether, the Undergarden, the Aether, the Twilight Forest: even there, something grows.")
    c.grid("mondes", "c", [
        "nethersdelight:propelplant_cane", "undergarden:gloomgourd", "undergarden:blisterberry", "undergarden:ditchbulb",
        "aether:blue_berry", "deep_aether:green_squash", "deep_aether:blue_squash", "deep_aether:purple_squash",
        "deep_aether:goldenleaf_berries", "twilightforest:torchberries", "atmospheric:ender_dragon_fruit",
        "alexscaves:giant_sweetberry"], cols=4)
    c.a("fin", "La main verte", "The Green Thumb", M.t_check("Mon potager est complet", "My garden is complete"),
        ["vignes", "mondes"], 4,
        "Tout pousse autour de toi. Les voisins viennent demander des conseils.",
        "Everything grows around you. The neighbours come asking for advice.")
    return c


def _arbres(txt):
    return txt.split()


VERGER = _arbres("""apricot asai_palm avocado banana beliy_naliv_apple blackthorn black_cherry breadfruit buddhas_hand
    cempedak cherry_plum citron copoazu cultivated_pear date_palm elderberry finger_lime flowering_crabapple
    golden_delicious_apple grandidiers_baobab granny_smith_apple grapefruit hawthorn jackfruit key_lime kumquat lemon lime
    mandarin mango nectarine orange osange_orange pandanus papaya peach persimmon plantain plum pomegranate pomelo
    prairie_crabapple purple_blackthorn red_banana red_delicious_apple rowan salak sand_pear satsuma soursop sour_cherry
    star_fruit sugar_apple sweet_crabapple sycamore_fig tangerine wild_cherry""")
NOIX = _arbres("""allspice almond beech brazil_nut butternut cacao candlenut carob cashew cinnamon clove coconut coffea
    copper_beech ginkgo hazel juniper nutmeg olive pecan pistachio star_anise sweet_chestnut walnut""")
ETRANGES = _arbres("""black_ember blue_yonder brown_amber cave_dweller firecracker flickering_sun foggy_blast
    moonlight_magic_crepe_myrtle night_fuchsia purple_spiral rainbow_gum rippling_willow slimy_delight soul_tree
    sparkle_cherry thunder_bolt time_traveller water_wonder""")
BOIS = _arbres("""alder aquilaria ash aspen balsa balsam_fir black_locust blue_mahoe boxwood brazilwood bull_pine cedar
    ceylon_ebony cocobolo cork_oak dogwood douglas_fir elm european_larch great_sallow greenheart holly hornbeam ipe
    white_ipe pink_ipe purple_ipe iroko kapok lawson_cypress loblolly_pine logwood mahogany monkey_puzzle myrtle_ebony
    old_fustic padauk pink_ivory purpleheart purple_crepe_myrtle red_crepe_myrtle red_maple rosewood rose_gum rubber_tree
    sandalwood sequoia silver_fir silver_lime socotra_dragon sugar_maple swamp_gum sweetgum teak tuscarora_crepe_myrtle
    wenge western_hemlock whitebeam white_poplar white_willow yellow_meranti yew zebrano""")
FRUITS = _arbres("""apricot asai_berry avocado banana beliy_naliv_apple sloe black_cherry breadfruit buddhas_hand cempedak
    cherry_plum citron copoazu pear date elderberry finger_lime flowering_crabapple golden_delicious_apple baobab_fruit
    granny_smith_apple grapefruit haw jackfruit key_lime kumquat lemon lime mandarin mango nectarine orange osange_orange
    hala_fruit papaya peach persimmon plantain plum pomegranate pomelo prairie_crabapple red_banana rowan
    snake_fruit sand_pear satsuma soursop sour_cherry star_fruit sweetsop sweet_crabapple fig tangerine wild_cherry
    sparkling_cherry planet_peach""")
NOIX_FRUITS = _arbres("""allspice almond beechnut brazil_nut butternut candlenut carob cashew clove coconut coffee_bean
    ginkgo_nut hazelnut juniper_berry nutmeg olive pecan pistachio star_anise chestnut walnut""")


def arboretum(M):
    c = M.chap("arboretum", "equinoxe_recueil", "L'arboretum", "The Arboretum", "productivetrees:orange_sapling",
               "Les arbres de Productive Trees : fruitiers, noyers, bois précieux et arbres étranges.",
               "Productive Trees' trees: fruit trees, nut trees, precious woods and strange trees.")
    c.M = M
    c.butin, c.choix = "butin_jardin", "choix_recueil"
    def rondins(pousse):  # les rondins de l'arbre, comme dans ATM10 (sinon une seconde pousse)
        rondin = pousse.replace("_sapling", "_log")
        return (rondin, 16) if rondin in M.CONNUS else (pousse, 1)

    sap = lambda ts: [f"productivetrees:{t}_sapling" for t in ts]
    c.sec("Palier I : le verger", "Tier I: The Orchard")
    intro(c, "intro", "Un arbre à la fois", "One Tree at a Time", "productivetrees:pollen",
          "Les nouveaux arbres naissent du pollen : récolte-le sur des feuilles, puis pose-le sur les feuilles d'un autre arbre.|Les abeilles transportent aussi le pollen d'un arbre à l'autre. JEI montre quels croisements donnent quel arbre.",
          "New trees are born from pollen: collect it from leaves, then place it on another tree's leaves.|Bees also carry pollen from tree to tree. JEI shows which crosses give which tree.")
    c.a("verger", "Les arbres fruitiers", "Fruit Trees", "productivetrees:orange_sapling", "intro", 2,
        "Pommiers, orangers, manguiers : un verger qui nourrit tout un village.",
        "Apple, orange and mango trees: an orchard that feeds a whole village.")
    c.grid("verger", "s", sap(VERGER), cols=10, don=rondins)
    c.a("fruits", "Les fruits du verger", "Orchard Fruits", "productivetrees:mango", "verger", 2,
        "Un panier qui déborde, de la pomme à la papaye.", "An overflowing basket, from apple to papaya.")
    c.grid("fruits", "f", [f"productivetrees:{f}" for f in FRUITS], cols=10, don=lambda i: (i, 8))
    c.sec("Palier II : noix et épices", "Tier II: Nuts and Spices")
    c.a("noix", "Les noyers et les épices", "Nut and Spice Trees", "productivetrees:walnut_sapling", "verger", 2,
        "Noyers, caféiers, cannelliers : la réserve de la cuisine.", "Walnut, coffee and cinnamon trees: the kitchen's pantry.")
    c.grid("noix", "s", sap(NOIX), cols=8, don=rondins)
    c.a("noix_recolte", "Noix, graines et épices", "Nuts, Beans and Spices", "productivetrees:walnut", "noix", 2,
        "Amandes, noix de cajou, clous de girofle : ça sent bon dans le grenier.",
        "Almonds, cashews, cloves: the attic smells good.")
    c.grid("noix_recolte", "f", [f"productivetrees:{f}" for f in NOIX_FRUITS], cols=7, don=lambda i: (i, 8))
    c.sec("Palier III : les bois du monde", "Tier III: Woods of the World")
    c.a("bois", "Les bois précieux", "Precious Woods", "productivetrees:teak_sapling", "noix", 3,
        "Teck, ébène, séquoia : chaque bois a sa couleur, pour des constructions uniques.",
        "Teak, ebony, sequoia: every wood has its colour, for unique builds.")
    c.grid("bois", "s", sap(BOIS), cols=10, don=rondins)
    c.sec("Palier IV : les arbres étranges", "Tier IV: Strange Trees")
    c.a("etranges", "Les arbres étranges", "Strange Trees", "productivetrees:time_traveller_sapling", "bois", 3,
        "Des arbres qui brillent, qui crépitent ou qui semblent venir d'ailleurs.",
        "Trees that glow, crackle or seem to come from elsewhere.")
    c.grid("etranges", "s", sap(ETRANGES), cols=6, don=rondins)
    c.a("fin", "Le grand arboretum", "The Great Arboretum", M.t_check("Tous mes arbres sont plantés", "All my trees are planted"),
        ["fruits", "noix_recolte", "etranges"], 4,
        "Une forêt entière, plantée arbre par arbre. Les écureuils te remercient.",
        "A whole forest, planted tree by tree. The squirrels thank you.")
    return c


def rayons(*bees):
    return [("productivebees:configurable_honeycomb", {"EntityTag": {"type": f"productivebees:{b}"}}, b) for b in bees]


def rucher(M):
    c = M.chap("rucher", "equinoxe_recueil", "Le rucher", "The Apiary", "productivebees:advanced_oak_beehive",
               "Les rayons de toutes les abeilles de Productive Bees, des abeilles sauvages aux abeilles de métal.",
               "Combs from every Productive Bees bee, from wild bees to metal bees.")
    c.M = M
    c.butin, c.choix = "butin_ruche", "choix_recueil"
    c.sec("Palier I : l'atelier de l'apiculteur", "Tier I: The Beekeeper's Workshop")
    intro(c, "intro", "Une abeille, un rayon", "One Bee, One Comb", "productivebees:bee_cage",
          "Chaque abeille produit son propre rayon de miel. On l'extrait à la centrifugeuse.|Les abeilles se croisent dans les ruches avancées (ou la chambre de reproduction) ; certaines naissent en nourrissant une abeille avec un bloc précis. JEI montre tous les croisements.",
          "Every bee makes its own honeycomb. Spin it in a centrifuge.|Bees breed in advanced hives (or the breeding chamber); some are born by feeding a bee a specific block. JEI shows every cross.")
    c.a("atelier", "Les outils de l'apiculteur", "The Beekeeper's Tools", "productivebees:centrifuge", "intro", 2,
        "Ruches, centrifugeuses, couveuse : tout ce qu'il faut pour un vrai rucher.",
        "Hives, centrifuges, incubator: everything a real apiary needs.")
    c.grid("atelier", "o", ["productivebees:" + f for f in (
        "advanced_oak_beehive", "expansion_box_oak", "bee_cage", "sturdy_bee_cage", "centrifuge", "powered_centrifuge",
        "heated_centrifuge", "breeding_chamber", "incubator", "catcher", "feeder", "bottler", "gene_indexer",
        "honey_generator", "upgrade_productivity", "upgrade_productivity_2", "upgrade_productivity_3",
        "upgrade_productivity_4", "upgrade_time", "upgrade_breeding", "upgrade_range", "upgrade_filter",
        "upgrade_simulator", "upgrade_comb_block")], cols=6)
    c.a("sauvages", "Les rayons sauvages", "Wild Combs", "minecraft:honeycomb", "intro", 2,
        "Les abeilles des nids sauvages, dans le bois, la neige, le sable ou le Nether.",
        "Bees from wild nests, in wood, snow, sand or the Nether.")
    c.grid("sauvages", "r", ["minecraft:honeycomb", "productivebees:sugarbag_honeycomb", "productivebees:honeycomb_ghostly",
                             "productivebees:honeycomb_milky", "productivebees:honeycomb_powdery"], cols=5)
    c.sec("Palier II : les rayons du monde", "Tier II: Combs of the World")
    c.a("monde", "Les rayons du monde", "Combs of the World", "minecraft:honeycomb_block", "sauvages", 2,
        "Charbon, fer, diamant, slime, ender : des abeilles pour presque tout ce qui se mine.",
        "Coal, iron, diamond, slime, ender: bees for almost everything you can mine.")
    c.grid("monde", "r", rayons(
        "coal", "copper", "iron", "gold", "redstone", "lapis", "emerald", "diamond", "amethyst", "rose_quartz",
        "crystalline", "obsidian", "glowing", "prismarine", "slimy", "magmatic", "frosty", "crimson", "warped",
        "brown_shroom", "red_shroom", "silky", "chocolate", "oily", "tea", "zombie", "skeletal", "sculk",
        "experience", "ender", "blazing", "withered", "netherite"), cols=8)
    c.sec("Palier III : les rayons des machines", "Tier III: Machine Combs")
    c.a("metaux", "Métaux et alliages", "Metals and Alloys", "productivebees:centrifuge", "monde", 2,
        "Étain, plomb, osmium, bronze, acier : la voie du Soleil passe aussi par la ruche.",
        "Tin, lead, osmium, bronze, steel: the Path of the Sun goes through the hive too.")
    c.grid("metaux", "r", rayons(
        "aluminum", "tin", "lead", "nickel", "silver", "zinc", "osmium", "radioactive", "uraninite", "brass", "bronze",
        "constantan", "electrum", "steel", "compressed_iron", "refined_glowstone", "refined_obsidian",
        "wasted_radioactive", "sulfur", "fluorite", "graphite", "hop_graphite", "scrapped"), cols=8)
    c.a("energie", "Énergie, réseaux et étoiles", "Energy, Networks and Stars", "productivebees:powered_centrifuge", "metaux", 3,
        "Cristaux de Powah, fluix d'AE2, réacteurs et métaux venus d'autres planètes.",
        "Powah crystals, AE2 fluix, reactors and metals from other planets.")
    c.grid("energie", "r", rayons(
        "energized_steel", "blazing_crystal", "niotic_crystal", "spirited_crystal", "nitro_crystal", "fluix", "silicon",
        "sky_steel", "spacial", "menril", "flux", "hyper_experience", "calorite", "desh", "ostrum", "cheese",
        "blutonium", "cyanite", "magentite", "inanite", "insanite", "ludicrite", "ridiculite"), cols=8)
    c.sec("Palier IV : les rayons de la magie", "Tier IV: Magic Combs")
    c.a("magie", "Les rayons de la magie", "Magic Combs", "botania:manasteel_ingot", "monde", 3,
        "Mana, runes, deorum, terrasteel : la voie de la Lune a aussi ses abeilles.",
        "Mana, runes, deorum, terrasteel: the Path of the Moon has its bees too.")
    c.grid("magie", "r", rayons("arcane", "arcane_crystal", "deorum", "rune", "stellarite", "elementium", "manasteel",
                                "terrasteel", "draconic"), cols=5)
    c.a("fin", "La reine des abeilles", "The Queen Bee", M.t_check("Mon rucher est complet", "My apiary is complete"),
        ["atelier", "energie", "magie"], 4,
        "Des centaines d'abeilles bourdonnent autour de toi. Elles semblent te reconnaître.",
        "Hundreds of bees buzz around you. They seem to recognise you.")
    return c


from quetes_audit import _discotheque  # noqa: E402
from quetes_eq_complements import plus  # noqa: E402

CHAPITRES = [armurerie, arsenal, herbier, potager, arboretum, rucher, poissons, table, plus(discotheque, _discotheque), trophees]
