"""L'Equinoxe : le chapitre des biomes, et les complements ajoutes a des chapitres existants apres le dernier
passage sur l'inventaire des mods (cuisines en plus, decoration, monstres revisites, utilitaires).
plus(fonction, complement) renvoie un chapitre dont les quetes de base ne changent pas : les complements
ajoutent seulement des sections a la fin. Voir quetes.py pour l'API."""


def plus(fn, extra):
    def chapitre(M):
        c = fn(M)
        extra(M, c)
        return c
    chapitre.__name__ = fn.__name__
    return chapitre


def biomes(M):
    c = M.chap("biomes", "equinoxe_mondes", "Les biomes du monde", "Biomes of the World", "biomesoplenty:jacaranda_sapling",
               "Biomes O' Plenty, Atmospheric, Autumnity, Galosphere et YUNG's Cave Biomes : le monde est plus varié qu'il n'y paraît.",
               "Biomes O' Plenty, Atmospheric, Autumnity, Galosphere and YUNG's Cave Biomes: the world is more varied than it looks.", True)
    c.sec("En surface", "On the Surface")
    c.a("jacaranda", "Le jacaranda", "The Jacaranda", "biomesoplenty:jacaranda_sapling", (), 1,
        "Biomes O' Plenty ajoute des dizaines de biomes. Celui-ci fleurit en violet.",
        "Biomes O' Plenty adds dozens of biomes. This one blooms in purple.")
    c.a("arbres_bop", "Les arbres du monde", "Trees of the World", ["biomesoplenty:fir_sapling", "biomesoplenty:mahogany_sapling", "biomesoplenty:magic_sapling"],
        "jacaranda", 1, "Sapin, acajou, bois magique : chaque biome a son arbre.", "Fir, mahogany, magic wood: every biome has its tree.")
    c.a("lavande", "Fleurs rares", "Rare Flowers", ["biomesoplenty:lavender", "biomesoplenty:glowflower", "biomesoplenty:burning_blossom"], "jacaranda", 1,
        "De la lavande des prairies à la fleur brûlante du Nether.", "From meadow lavender to the Nether's burning blossom.", opt=True)
    c.a("erable", "L'érable", "The Maple", "autumnity:maple_sapling", (), 1,
        "Autumnity : une forêt rouge et or, l'automne toute l'année.", "Autumnity: a red and gold forest, autumn all year round.")
    c.a("sirop", "La sève d'érable", "Maple Sap", "autumnity:sap_bottle", "erable", 1,
        "Une bûche d'érable qui coule, une fiole dessous.", "A dripping maple log, a bottle beneath.")
    c.a("crepes", "Les crêpes", "Pancakes", ("autumnity:pancake", 4), "sirop", 1,
        "Avec du sirop, évidemment.", "With syrup, obviously.", opt=True)
    c.a("escargot", "La coquille d'escargot", "The Snail Shell", "autumnity:snail_shell_chestplate", "erable", 1,
        "Les escargots des forêts d'automne laissent une coquille solide.", "Autumn forest snails leave a sturdy shell.", opt=True)
    c.a("desert", "Le désert d'Atmospheric", "Atmospheric's Desert", ["atmospheric:aloe_kernels", "atmospheric:barrel_cactus"], (), 1,
        "Atmospheric : déserts rouges, forêts tropicales, dunes. L'aloe soigne les coups de soleil.",
        "Atmospheric: red deserts, rainforests, dunes. Aloe soothes sunburn.")
    c.a("fruit_dragon", "Le fruit du dragon", "Dragon Fruit", "atmospheric:dragon_fruit", "desert", 1,
        "Un fruit rose et étrange. Il en existe une version dorée, et une de l'End...", "A strange pink fruit. There's a golden version, and an End one...")
    c.a("passion", "Fruits de la passion et oranges", "Passion Fruit and Oranges", ["atmospheric:passion_fruit", "atmospheric:blood_orange"], "desert", 1,
        "Les fruits de la forêt tropicale.", "Rainforest fruits.", opt=True)
    c.sec("Sous la surface", "Below the Surface")
    c.a("argent", "L'argent", "Silver", ("immersiveengineering:raw_silver", 8), (), 1,
        "Galosphere : de nouvelles grottes de cristal, et un métal brillant.", "Galosphere: new crystal caves, and a shiny metal.")
    c.a("allurite", "Allurite et lumière", "Allurite and Lumiere", [("galosphere:allurite_shard", 4), ("galosphere:lumiere_shard", 4)], "argent", 1,
        "Deux cristaux, un rose et un doré, dans des grottes qui brillent.", "Two crystals, one pink and one golden, in glowing caves.")
    c.a("barometre", "Le baromètre", "The Barometer", "galosphere:barometer", "allurite", 1,
        "Il prévoit la pluie et l'orage.", "It forecasts rain and storms.", opt=True)
    c.a("spectre", "Le spectre", "The Spectre", "galosphere:bottle_of_spectre", "allurite", 2,
        "Une créature de cristal que l'on peut apprivoiser, et qui voit pour toi.", "A crystal creature you can tame, and that sees for you.", opt=True)
    c.a("lampe", "La lampe de lumière", "The Lumiere Lamp", "galosphere:lumiere_lamp", "allurite", 1,
        "Une lumière dorée pour les galeries.", "A golden light for the tunnels.", opt=True)
    c.a("marbre", "Le grès ancien", "Ancient Sandstone", [("yungscavebiomes:ancient_sandstone", 16), ("yungscavebiomes:ice_sheet", 4)], (), 1,
        "YUNG's Cave Biomes : déserts souterrains, grottes de glace et de calcaire.", "YUNG's Cave Biomes: underground deserts, ice and limestone caves.")
    c.a("peche_epineuse", "La pêche épineuse", "The Prickly Peach", "yungscavebiomes:prickly_peach", "marbre", 1,
        "Un fruit qui pousse sur des cactus souterrains.", "A fruit that grows on underground cacti.", opt=True)
    c.a("voyageur", "Un grand voyageur", "A Great Traveller", M.t_check("J'ai vu dix biomes différents", "I've seen ten different biomes"),
        ["arbres_bop", "erable", "desert", "allurite"], 3,
        "Forêts rouges, déserts de sable rouge, grottes de cristal. Le monde est immense, et tu l'as parcouru.",
        "Red forests, red sand deserts, crystal caves. The world is huge, and you have travelled it.")
    return c


def _ferme(M, c):
    c.sec("Encore plus de cuisine", "Even More Cooking")
    c.a("abnormals", "Abnormals Delight", "Abnormals Delight", ["abnormals_delight:maple_glazed_bacon", "abnormals_delight:escargot"], "planche", 1,
        "Les ingrédients des biomes d'Abnormals, à la façon de Farmer's Delight.", "Ingredients from the Abnormals biomes, Farmer's Delight style.", opt=True)
    c.a("alexs", "Alex's Delight", "Alex's Delight", ["alexsdelight:bison_burger", "alexsdelight:kangaroo_stew"], "planche", 1,
        "Les animaux d'Alex's Mobs passent à la casserole.", "Alex's Mobs animals go into the pot.", opt=True)
    c.a("slime", "Slime Delight", "Slime Delight", ["slime_delight:gelatin_candy", "slime_delight:magma_cream_pudding"], "planche", 1,
        "Bonbons gélatineux et puddings brûlants.", "Jelly sweets and scorching puddings.", opt=True)
    c.a("mais", "Le maïs de la récolte hantée", "Haunted Harvest Corn", [("hauntedharvest:corn", 8), "hauntedharvest:popcorn"], "planche", 1,
        "Haunted Harvest : du maïs, du pop-corn, et des bonbons pour la nuit d'Halloween.", "Haunted Harvest: corn, popcorn, and sweets for Halloween night.", opt=True)
    c.a("bonbons", "Le sac de bonbons", "The Candy Bag", "hauntedharvest:paper_bag", "mais", 1,
        "Le soir d'Halloween, les villageois en donnent.", "On Halloween night, villagers hand some out.", opt=True)


def _deco(M, c):
    c.sec("Encore plus de styles", "Even More Styles")
    c.a("architecte", "La scie de l'architecte", "The Architect's Cutter", "domum_ornamentum:architectscutter", (), 1,
        "Domum Ornamentum : colombages, bardeaux et piliers, dans les matériaux de ton choix.", "Domum Ornamentum: timber frames, shingles and pillars, in the materials of your choice.")
    c.a("foyer", "Cheminées et parquets", "Chimneys and Parquet", ["hearth_and_home:brick_chimney", "hearth_and_home:oak_parquet"], (), 1,
        "Hearth and Home : de quoi rendre une maison chaleureuse.", "Hearth and Home: everything to make a house cosy.")
    c.a("scierie_bois", "Les planches de Woodworks", "Woodworks Boards", ("woodworks:oak_boards", 16), (), 1,
        "Des planches posées en long, pour des sols et des murs plus beaux.", "Boards laid lengthwise, for nicer floors and walls.")
    c.a("lanternes", "Lanternes et plaques", "Lanterns and Plaques", ["suppsquared:copper_lantern", "suppsquared:item_shelf_dark_oak"], (), 1,
        "Supplementaries Squared : encore plus de petits objets de déco.", "Supplementaries Squared: even more little decorations.", opt=True)
    c.a("musique", "Un instrument de musique", "A Musical Instrument", ["xercamusic:guitar", "xercamusic:music_sheet"], (), 1,
        "Joue un air pour tes amis. Ou contre eux.", "Play a tune for your friends. Or against them.", opt=True)
    c.a("structures", "Jarres et braseros", "Jars and Braziers", ["valhelsia_structures:glazed_jar", "valhelsia_structures:brazier"], (), 1,
        "Les objets des vieilles ruines, pour décorer chez toi.", "Items from old ruins, to decorate your home.", opt=True)
    c.a("papillons", "Un bocal de papillons de nuit", "A Moth Jar", "pridemoths:moth_jar", (), 1,
        "Des papillons de nuit colorés, attrapés dans un bocal.", "Colourful moths, caught in a jar.", opt=True)


def _bestiaire(M, c):
    c.sec("Monstres revisités", "Monsters Revisited")
    c.a("creepers", "Les creepers des biomes", "Biome Creepers", M.kill("creeperoverhaul:desert_creeper"), (), 1,
        "Creeper Overhaul : chaque biome a son creeper, avec ses propres tours.", "Creeper Overhaul: every biome has its creeper, with its own tricks.")
    c.a("endermen", "Les endermen des biomes", "Biome Endermen", M.kill("endermanoverhaul:cave_enderman"), (), 1,
        "Enderman Overhaul : des endermen des grottes, des déserts, des récifs...", "Enderman Overhaul: endermen of caves, deserts, reefs...")
    c.a("perles", "Des perles étranges", "Strange Pearls", ["endermanoverhaul:soul_pearl", "endermanoverhaul:icy_pearl"], "endermen", 1,
        "Chaque enderman laisse une perle différente, avec son propre pouvoir.", "Each enderman leaves a different pearl, with its own power.", opt=True)
    c.a("lame_corrompue", "La lame corrompue", "The Corrupted Blade", "endermanoverhaul:corrupted_blade", "perles", 2,
        "Une épée des endermen de l'End.", "A sword of the End's endermen.", opt=True)


def _qualite(M, c):
    c.sec("Petits utilitaires", "Small Utilities")
    c.a("plaque_vecteur", "La plaque vectorielle", "The Vector Plate", ("darkutils:vector_plate", 4), (), 1,
        "Dark Utilities : un tapis qui pousse tout ce qui marche dessus.", "Dark Utilities: a pad that pushes anything walking on it.")
    c.a("charmes", "Les charmes", "Charms", ["darkutils:charm_sleep", "darkutils:charm_portal"], "plaque_vecteur", 1,
        "Dormir sans lit, traverser les portails plus vite...", "Sleep without a bed, cross portals faster...", opt=True)
    c.a("enclos", "L'enclos à animaux", "The Animal Pen", ["animal_pen:animal_cage", "animal_pen:animal_pen_oak"], (), 1,
        "Animal Pen : des animaux en cage, qu'on transporte et qui produisent.", "Animal Pen: caged animals you can carry, which produce.", opt=True)
    c.a("filtres", "Les filtres d'objets", "Item Filters", "itemfilters:tag", (), 1,
        "Item Filters : des filtres par tag, par mod, par nom.", "Item Filters: filters by tag, by mod, by name.", opt=True)
