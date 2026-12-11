"""Contenu des chapitres de mods des quetes Eternal Craft (utilise par tools/quetes.py).

Chaque chapitre est une fonction qui recoit le module quetes (M) et renvoie un Chapter.
c.a(cle, titre, taches, dependances, palier, "phrase d'ambiance | explication pratique", recompenses en plus)
Paliers : 1 etape, 2 palier, 3 quete cle (hexagone), 4 accomplissement final.
Les textes sont ecrits pour Eternal Craft (theme de l'equinoxe) ; la logique des chapitres par mod,
des paliers de recompenses et des quetes cles s'inspire des grands packs (ATM), sans en reprendre le contenu.
"""


def _ch(M, key, group, title, icon, subtitle, optional=False):
    color = {"equinoxe": M.EQ, "soleil": M.SOL, "lune": M.LUNE}[group]
    return M.Chapter(key, group, color + title, icon, subtitle, optional)


# =================================================================== L'EQUINOXE
def ferme_cuisine(M):
    c = _ch(M, "ferme_cuisine", "equinoxe", "Ferme et cuisine", "farmersdelight:cooking_pot",
            "Cultiver, cuisiner, bien manger : Farmer's Delight et les mods Let's Do.", True)
    c.a("couteau", "Un couteau de cuisine", "farmersdelight:flint_knife", (), 1,
        "Toute bonne cuisine commence par un bon couteau. Même en silex.|Le couteau récolte la paille sur les herbes hautes et découpe les aliments.")
    c.a("potager", "Le potager", [("farmersdelight:tomato", 8), ("farmersdelight:cabbage", 8), ("farmersdelight:onion", 8), ("farmersdelight:rice", 8)],
        "couteau", 1, "Les graines sauvages poussent dans l'herbe des plaines et près de l'eau. Il suffit de regarder par terre.")
    c.a("planche", "La planche à découper", "farmersdelight:cutting_board", "couteau", 1,
        "Pose un aliment dessus, frappe avec le couteau. Simple, efficace.")
    c.a("marmite", "La marmite", "farmersdelight:cooking_pot", "couteau", 1,
        "Un feu dessous, des ingrédients dedans, et la magie opère.|Place la marmite sur un feu de camp ou une cuisinière.")
    c.a("poele", "Poêle et cuisinière", ["farmersdelight:skillet", "farmersdelight:stove"], "marmite", 1,
        "Une cuisinière ne s'éteint jamais. Pratique pour les grandes tablées.")
    c.a("compost", "Une terre riche", ["farmersdelight:organic_compost", ("farmersdelight:rich_soil", 4)], "potager", 2,
        "Le compost se transforme tout seul en terre riche. Les cultures y poussent plus vite, les champignons y deviennent géants.")
    c.a("ragout", "Un ragoût réconfortant", "farmersdelight:beef_stew", ["marmite", "potager"], 1,
        "Rien de tel après une longue nuit à miner.")
    c.a("vigne", "La vigne", [("vinery:red_grape", 16), ("vinery:white_grape", 16)], "potager", 1,
        "Les raisins sauvages se cachent dans les plaines et les jungles. La patience fait le reste.")
    c.a("pressoir", "Le pressoir", "vinery:apple_press", "vigne", 1, "Écraser des raisins, c'est un art. Ou un sport.")
    c.a("tonneau", "Le tonneau de fermentation", "vinery:fermentation_barrel", "pressoir", 1,
        "Le temps fait son œuvre dans le noir et le silence.")
    c.a("vin", "Un grand cru", "vinery:red_wine", "tonneau", 2, "À boire avec modération, même pour un aventurier.")
    c.a("boulanger", "Le plan du boulanger", "bakery:baker_station", "planche", 1,
        "Farine, eau, et un peu d'amour.")
    c.a("baguette", "Une baguette bien croustillante", ("bakery:baguette", 4), "boulanger", 1, "Indispensable.")
    c.a("houblon", "Le houblon", ("brewery:hops", 16), "potager", 1, "Une plante grimpante au parfum amer.")
    c.a("brasserie", "La brasserie", ["brewery:wooden_brewingstation", "brewery:beer_mug"], "houblon", 2,
        "Une chope bien fraîche après une journée de construction.")
    c.a("ferme", "Épouvantail et arroseur", ["farm_and_charm:scarecrow", "farm_and_charm:water_sprinkler"], "compost", 1,
        "Les corbeaux n'ont qu'à bien se tenir.")
    c.a("mangeoire", "La mangeoire", "farm_and_charm:feeding_trough", "ferme", 1, "Des animaux bien nourris se reproduisent tout seuls.")
    c.a("festin", "Un festin pour l'équipe", ["farmersdelight:roast_chicken_block", "farmersdelight:shepherds_pie_block",
                                              "farmersdelight:honey_glazed_ham_block"], ["ragout", "poele"], 3,
        "Le jour et la nuit sont égaux, et la table est pleine. C'est ça, l'équinoxe.|Ces plats se posent au sol et se partagent à plusieurs.")
    return c


def stockage(M):
    c = _ch(M, "stockage", "equinoxe", "Rangement", "sophisticatedbackpacks:backpack",
            "Sacs, coffres et tiroirs : ne plus jamais chercher ses affaires.", True)
    c.a("sac", "Un sac à dos", "sophisticatedbackpacks:backpack", (), 1,
        "Le meilleur ami de l'explorateur.|Clic droit en le tenant pour l'ouvrir, ou pose-le au sol.")
    c.a("ramassage", "Ramassage automatique", "sophisticatedbackpacks:pickup_upgrade", "sac", 1,
        "Les objets filent dans le sac tout seuls.")
    c.a("aimant", "L'aimant", "sophisticatedbackpacks:magnet_upgrade", "ramassage", 1, "Plus besoin de courir après les objets.")
    c.a("sac_fer", "Un sac en fer", "sophisticatedbackpacks:iron_backpack", "sac", 1, "Plus de place, plus d'emplacements d'amélioration.")
    c.a("sac_or", "Un sac en or", "sophisticatedbackpacks:gold_backpack", "sac_fer", 2, "Ça brille, et ça contient beaucoup.")
    c.a("sac_diamant", "Un sac en diamant", "sophisticatedbackpacks:diamond_backpack", "sac_or", 3,
        "Une petite maison sur le dos.")
    c.a("coffre", "Coffres améliorables", "sophisticatedstorage:chest", (), 1,
        "Un coffre qui grandit avec toi.|Les améliorations de palier le transforment sans rien vider.")
    c.a("coffre_fer", "Un coffre en fer", "sophisticatedstorage:basic_to_iron_tier_upgrade", "coffre", 1, "Un clic droit et c'est fait.")
    c.a("tiroirs", "Les tiroirs", ("storagedrawers:oak_full_drawers_1", 4), (), 1,
        "Un seul type d'objet par tiroir, mais énormément de place.")
    c.a("compacteur", "Le tiroir compacteur", "storagedrawers:compacting_drawers_3", "tiroirs", 1,
        "Mets des pépites, récupère des lingots. Et inversement.")
    c.a("controleur", "Le contrôleur de tiroirs", "storagedrawers:controller", "tiroirs", 2,
        "Un seul point d'entrée pour tout un mur de tiroirs.")
    return c


def colonies(M):
    c = _ch(M, "colonies", "equinoxe", "Colonies", "minecolonies:supplycampdeployer",
            "MineColonies : fonde un village de colons et regarde-le grandir.", True)
    c.a("camp", "Le camp de ravitaillement", "minecolonies:supplycampdeployer", (), 1,
        "Toute colonie commence par une tente et un peu de courage.|Pose-le, il construit un petit camp avec un coffre de départ.")
    c.a("mairie", "L'hôtel de ville", "minecolonies:blockhuttownhall", "camp", 2,
        "Le cœur de ta colonie. Choisis bien l'endroit : tout se construira autour.")
    c.a("sceptre", "L'outil de construction", "structurize:sceptergold", "mairie", 1,
        "Il montre où chaque bâtiment va se poser, avant même la première pierre.")
    c.a("batisseur", "Le bâtisseur", "minecolonies:blockhutbuilder", "mairie", 1,
        "Il construit tout le reste. Donne-lui des matériaux, il fera des merveilles.")
    c.a("maison", "Une maison pour les colons", "minecolonies:blockhutcitizen", "batisseur", 1, "Plus de maisons, plus de colons.")
    c.a("cuisine", "Le restaurant", "minecolonies:blockhutcook", "batisseur", 1, "Des colons qui mangent bien travaillent bien.")
    c.a("bucheron", "Bûcheron et mineur", ["minecolonies:blockhutlumberjack", "minecolonies:blockhutminer"], "batisseur", 1,
        "Le bois et la pierre ne viendront pas tout seuls.")
    c.a("fermier", "Fermier et pêcheur", ["minecolonies:blockhutfarmer", "minecolonies:blockhutfisherman"], "cuisine", 1,
        "De quoi remplir les assiettes du restaurant.")
    c.a("garde", "La tour de garde", "minecolonies:blockhutguardtower", "maison", 1, "Les nuits sont longues, et les zombies curieux.")
    c.a("entrepot", "Entrepôt et coursier", ["minecolonies:blockhutwarehouse", "minecolonies:blockhutdeliveryman"], "bucheron", 2,
        "Les objets circulent tout seuls entre les bâtiments.")
    c.a("torche", "La Méga Torche", "torchmaster:megatorch", "garde", 1,
        "Elle empêche les monstres d'apparaître dans un grand rayon. Les gnomes de Terramity aussi.")
    c.a("universite", "L'université", "minecolonies:blockhutuniversity", ["entrepot", "fermier"], 3,
        "Le savoir rend la colonie plus forte, recherche après recherche.")
    return c


def exploration(M):
    c = _ch(M, "exploration", "equinoxe", "Exploration", "minecraft:compass",
            "Grottes, structures, autres dimensions : le monde est plus grand qu'il n'y paraît.")
    c.a("boussole", "La boussole des biomes", "naturescompass:naturescompass", (), 1,
        "Elle indique le chemin vers n'importe quel biome. Pratique pour les cueilleurs de fleurs rares.")
    c.a("nether", "Le Nether", M.t_dim("minecraft:the_nether", "minecraft:obsidian"), "boussole", 2,
        "Un monde de feu, de lave et de forteresses.|Un portail d'obsidienne, un briquet, et beaucoup de prudence.")
    c.a("crepuscule", "La Forêt du Crépuscule", M.t_dim("twilightforest:twilight_forest", "twilightforest:twilight_portal_miniature_structure"),
        "boussole", 2, "Un monde où le soleil ne se lève jamais tout à fait.|Jette un diamant dans un bassin d'eau entouré de fleurs.")
    c.a("aether", "L'Aether", M.t_dim("aether:the_aether", "minecraft:glowstone"), "boussole", 2,
        "Des îles flottantes, au-dessus des nuages, plus près du soleil.|Un portail en pierre lumineuse, allumé avec un seau d'eau.")
    c.a("undergarden", "L'Undergarden", M.t_dim("undergarden:undergarden", "undergarden:catalyst"), "boussole", 2,
        "Sous le monde, un autre monde, où personne n'a jamais vu le ciel.|Un portail en pierre taillée, allumé avec le catalyseur.")
    c.a("ruche", "La Bumblezone", M.t_dim("the_bumblezone:the_bumblezone", "minecraft:bee_nest"), "boussole", 1,
        "Une dimension entière de miel et d'abeilles. Bzzz.|Lance une perle de l'Ender dans un nid d'abeilles.")
    c.a("otherside", "L'Autre Côté", M.t_dim("deeperdarker:otherside", "deeperdarker:heart_of_the_deep"), "nether", 2,
        "Derrière les cités antiques, le silence a un royaume.")
    c.a("end", "L'End", M.t_dim("minecraft:the_end", "minecraft:ender_eye"), "nether", 2,
        "Le bout du monde. Il y a quelqu'un qui t'attend là-bas.")
    c.a("grottes", "Les grottes d'Alex", [("alexscaves:galena", 8),
                                          ("alexscaves:raw_scarlet_neodymium", 4)], "boussole", 1,
        "Les cartes au trésor des grottes mènent vers des cavernes magnétiques, primordiales ou toxiques.|La galène vient des Forlorn Hollows, le néodyme des grottes magnétiques.")
    c.a("voyageur", "Grand voyageur", M.t_check("J'ai tout vu"), ["crepuscule", "aether", "undergarden", "otherside", "end"], 3,
        "Tu as marché sous six ciels différents. Peu de gens peuvent en dire autant.")
    return c


def boss(M):
    c = _ch(M, "boss", "equinoxe", "Les grands ennemis", "minecraft:dragon_head",
            "Les boss du monde, à affronter de préférence en équipe.", True)
    k = M.kill
    c.a("gardien", "Le grand gardien", k("minecraft:elder_guardian", 1, "minecraft:prismarine_shard"), (), 2,
        "Au fond des monuments marins, un vieux poisson très grognon.")
    c.a("wither", "Le Wither", k("minecraft:wither", 1, "minecraft:wither_skeleton_skull"), (), 3,
        "Trois crânes, du sable des âmes, et une très mauvaise idée.|Combats-le loin de ta base. Très loin.")
    c.a("dragon", "Le dragon de l'End", k("minecraft:ender_dragon", 1, "minecraft:dragon_egg"), (), 3,
        "Elle règne sur l'End depuis toujours. Plus pour longtemps.")
    c.a("warden", "Le Warden", k("minecraft:warden", 1, "minecraft:echo_shard"), (), 3,
        "Il ne voit rien. Il entend tout. Marche doucement.", opt=True)
    c.a("naga", "La Naga", k("twilightforest:naga", 1, "twilightforest:naga_scale"), (), 2,
        "La gardienne de la cour de la Forêt du Crépuscule. Elle ouvre la voie aux autres.")
    c.a("liche", "La Liche", k("twilightforest:lich", 1, "twilightforest:lich_tower_miniature_structure"), "naga", 2,
        "Au sommet de sa tour, elle se cache derrière ses copies.")
    c.a("minoshroom", "Le Minoshroom", k("twilightforest:minoshroom", 1, "twilightforest:mazebreaker_pickaxe"), "liche", 2,
        "Au cœur du labyrinthe, une vache très, très en colère.")
    c.a("hydre", "L'Hydre", k("twilightforest:hydra", 1, "twilightforest:fiery_blood"), "liche", 3,
        "Trois têtes, un marais de feu, et zéro patience.")
    c.a("ur_ghast", "L'Ur-Ghast", k("twilightforest:ur_ghast", 1, "twilightforest:fiery_tears"), "hydre", 3,
        "Au sommet de la tour noire, ses larmes brûlent.")
    c.a("reine", "La Reine des neiges", k("twilightforest:snow_queen", 1, "twilightforest:ice_bomb"), "hydre", 3,
        "Le palais de glace a une maîtresse, et elle n'aime pas les visiteurs.")
    c.a("valkyrie", "La Reine des Valkyries", k("aether:valkyrie_queen", 1, "aether:silver_dungeon_key"), (), 2,
        "Dans le temple d'argent de l'Aether, elle attend un adversaire digne d'elle.")
    c.a("esprit_soleil", "L'Esprit du Soleil", k("aether:sun_spirit", 1, "aether:gold_dungeon_key"), "valkyrie", 3,
        "Le maître de l'Aether, plus près du soleil que quiconque. Le symbole même de la Voie du Soleil.")
    c.a("wroughtnaut", "Le Wroughtnaut ferreux", k("mowziesmobs:ferrous_wroughtnaut", 1, "mowziesmobs:wrought_axe"), (), 2,
        "Une armure vide qui garde son donjon souterrain. Frappe-le dans le dos.")
    c.a("frostmaw", "Le Frostmaw", k("mowziesmobs:frostmaw", 1, "mowziesmobs:ice_crystal"), (), 2,
        "Il dort dans la neige. Mieux vaut ne pas le réveiller... sauf si on veut son cristal.")
    c.a("cornelia", "La capitaine Cornelia", k("aquamirae:captain_cornelia", 1, "aquamirae:ship_graveyard_echo"), (), 2,
        "Sur son navire fantôme des mers glacées, elle cherche encore son équipage.")
    c.a("legende", "Une légende vivante", M.t_check("Je suis une légende"), ["wither", "dragon", "ur_ghast", "reine", "esprit_soleil"], 4,
        "On racontera tes combats au coin du feu, dans chaque colonie du monde.")
    return c


def eternite(M):
    c = _ch(M, "eternite", "equinoxe", "L'Éternité", "minecraft:nether_star",
            "Le chapitre final : réunir le meilleur du Soleil, de la Lune et de l'Équinoxe.")
    c.a("part_soleil", M.SOL + "La part du Soleil", [("create:precision_mechanism", 4), "mekanism:ultimate_control_circuit",
                                                     "ae2:singularity", "ad_astra:calorite_ingot"], (), 3,
        "Le savoir des machines, de la rotation à la conquête des étoiles.")
    c.a("part_lune", M.LUNE + "La part de la Lune", ["botania:terrasteel_ingot", "ars_nouveau:archmage_spell_book",
                                                     "malum:block_of_soul_stained_steel", "forbidden_arcanus:stellarite_piece"], (), 3,
        "Le savoir des mystères, du mana aux âmes.")
    c.a("part_equinoxe", M.EQ + "La part de l'Équinoxe", ["minecraft:nether_star", "minecraft:dragon_egg",
                                                         "twilightforest:fiery_ingot", "minecraft:totem_of_undying"], (), 3,
        "Les trophées de tes plus grands combats.")
    c.a("eternite", "&dL'Éternité", M.t_check("Pour toujours"), ["part_soleil", "part_lune", "part_equinoxe"], 4,
        "Le soleil se lève, la lune se couche, et tout recommence. Ce monde est le tien, pour toujours.|Merci d'avoir joué à Eternal Craft.")
    return c


# =================================================================== VOIE DU SOLEIL
def usines(M):
    c = _ch(M, "usines", "soleil", "Create : usines", "create:mechanical_crafter",
            "Après les bases : automatiser, assembler, électrifier. À faire après « Les engrenages ».")
    c.a("bruleur", "Le brûleur à blaze", "create:blaze_burner", (), 1,
        "Un blaze en cage, nourri au charbon. Il chauffe tes bassins pour le laiton et plus encore.|Capture un blaze avec une cage vide (clic droit).")
    c.a("remplisseur", "Bec verseur et vidangeur", ["create:spout", "create:item_drain"], (), 1,
        "Remplir et vider des récipients sans les mains.")
    c.a("broyeur", "Les roues de broyage", ("create:crushing_wheel", 2), (), 2,
        "Deux roues qui tournent face à face : un minerai entre, deux en sortent (ou presque).")
    c.a("deployeur", "Le déployeur", "create:deployer", (), 1, "Une main mécanique qui fait tout ce que tu ferais : poser, frapper, utiliser.")
    c.a("bras", "Le bras mécanique", "create:mechanical_arm", "deployeur", 2, "Il prend ici, il pose là. Infatigable.")
    c.a("assembleur", "L'assembleur mécanique", ("create:mechanical_crafter", 9), "deployeur", 2,
        "Pour les recettes trop grandes pour un établi.")
    c.a("sequence", "Assemblage séquencé", "create:precision_mechanism", ["deployeur", "remplisseur"], 1,
        "Plusieurs étapes, dans l'ordre, sur un tapis. C'est ainsi que naît la précision.")
    c.a("moteur", "Le moteur électrique", ["createaddition:electric_motor", "createaddition:alternator"], "sequence", 2,
        "Create Crafts and Additions transforme la rotation en électricité, et inversement.")
    c.a("laminoir", "Le laminoir", "createaddition:rolling_mill", "moteur", 1, "Des plaques, des tiges, des fils.")
    c.a("trancheur", "Le trancheur", "sliceanddice:slicer", "deployeur", 1, "Pour automatiser la cuisine de Farmer's Delight.")
    c.a("enchantement", "Enchanter à la chaîne", "create_enchantment_industry:blaze_enchanter", "remplisseur", 2,
        "L'expérience devient un liquide. Elle se stocke, se transporte, se verse.")
    c.a("canon", "Le canon", ["createbigcannons:cannon_mount", "createbigcannons:cast_iron_cannon_barrel"], "assembleur", 2,
        "Create Big Cannons : pour défendre la base... ou faire de très gros trous.", opt=True)
    c.a("usine", M.SOL + "Une vraie usine", M.t_check("Mon usine tourne toute seule"), ["bras", "assembleur", "moteur"], 3,
        "Le bruit des engrenages, le cliquetis des tapis : la musique du Soleil.")
    return c


def rails(M):
    c = _ch(M, "rails", "soleil", "Les rails", "create:track_station",
            "Les trains de Create et Steam 'n' Rails : relier les bases, les colonies et les mines.")
    c.a("voie", "Une voie ferrée", ("create:track", 32), (), 1,
        "Des traverses, des rails, et l'horizon.|La voie se pose en ligne droite ou en courbe : vise un point au loin avec la voie en main.")
    c.a("boitier", "Le boîtier ferroviaire", ("create:railway_casing", 8), (), 1, "La base de toute locomotive.")
    c.a("gare", "La gare", "create:track_station", "voie", 1, "Le point de départ de chaque voyage.")
    c.a("commandes", "Le poste de conduite", "create:controls", "boitier", 1, "Assis aux commandes, tu tiens le monde au bout des rails.")
    c.a("train", M.SOL + "Ton premier train", M.t_check("Tchou tchou !"), ["gare", "commandes"], 3,
        "Assemble-le à la gare : un poste de conduite, des roues (bogies), et tout ce que tu veux dessus.")
    c.a("signal", "Les signaux", ("create:track_signal", 2), "train", 1, "Deux trains, une seule voie : les signaux évitent la catastrophe.")
    c.a("horaire", "L'horaire", "create:schedule", "train", 2, "Ton train part et revient tout seul, à l'heure dite.")
    c.a("semaphore", "Le sémaphore", "railways:semaphore", "signal", 1, "Le charme des vieux chemins de fer.", opt=True)
    c.a("conducteur", "La casquette du conducteur", "railways:white_conductor_cap", "horaire", 1,
        "Pose-la sur un animal : il conduira le train pour toi.", opt=True)
    return c


def airs(M):
    c = _ch(M, "airs", "soleil", "Dans les airs", "vs_eureka:oak_ship_helm",
            "Valkyrien Skies, Eureka et Clockwork : du radeau volant au grand dirigeable.")
    c.a("barre", "La barre du navire", "vs_eureka:oak_ship_helm", (), 1,
        "Tout navire volant commence par une barre.|Pose-la sur ta construction : clic droit pour l'assembler en navire.")
    c.a("ballon", "Des ballons", ("vs_eureka:white_balloon", 8), "barre", 1, "Plus il y a de ballons, plus ça monte.")
    c.a("moteur", "Le moteur", "vs_eureka:engine", "barre", 1, "Il avance au charbon. Le vent n'a qu'à bien se tenir.")
    c.a("ancre", "L'ancre", "vs_eureka:anchor", "barre", 1, "Pour rester bien sagement en place à quai.")
    c.a("envol", M.SOL + "Premier envol", M.t_check("Je vole !"), ["ballon", "moteur"], 3,
        "Le sol s'éloigne, les nuages approchent. Le Soleil n'a jamais été si proche.|Garde ton navire petit au début : moins de blocs, moins de lag.")
    c.a("clockwork", "La physique de Clockwork", "vs_clockwork:physics_infuser", "envol", 2,
        "Clockwork ajoute des ailes, des hélices et des mécanismes pour les grands navires.")
    c.a("aile", "Des ailes", ("vs_clockwork:wing", 4), "clockwork", 1, "Pour planer au lieu de flotter.")
    c.a("dirigeable", M.SOL + "Le grand dirigeable", M.t_check("Mon dirigeable est prêt"), ["aile", "ancre"], 3,
        "Une maison qui vole. La liberté absolue.")
    return c


def mekanism(M):
    c = _ch(M, "mekanism", "soleil", "Mekanism", "mekanism:metallurgic_infuser",
            "Minerais multipliés, énergie, et machines de plus en plus folles.")
    c.a("osmium", "L'osmium", ("mekanism:ingot_osmium", 8), (), 1,
        "Un métal bleuté, la base de tout Mekanism.|On le trouve sous terre, comme le fer.")
    c.a("infuseur", "L'infuseur métallurgique", "mekanism:metallurgic_infuser", "osmium", 2,
        "La machine qui fabrique les alliages de Mekanism. Tout commence ici.")
    c.a("acier", "L'acier", ("mekanism:ingot_steel", 8), "infuseur", 1, "Du fer et du charbon infusés ensemble.")
    c.a("boitier", "Le boîtier en acier", "mekanism:steel_casing", "acier", 1, "Le cœur de chaque machine de Mekanism.")
    c.a("circuit", "Le circuit de base", ("mekanism:basic_control_circuit", 4), "infuseur", 1, "Un peu d'osmium, un peu de redstone.")
    c.a("generateur", "Le générateur de chaleur", "mekanismgenerators:heat_generator", "boitier", 1,
        "De la lave ou du bois, et voilà de l'énergie.")
    c.a("cable", "Les câbles universels", ("mekanism:basic_universal_cable", 16), "generateur", 1, "L'énergie voyage de machine en machine.")
    c.a("cube", "Le cube d'énergie", "mekanism:basic_energy_cube", "cable", 1, "Pour stocker l'énergie de la journée.")
    c.a("enrichissement", "La chambre d'enrichissement", "mekanism:enrichment_chamber", ["boitier", "circuit"], 2,
        "Un minerai, deux lingots. Le premier pas vers la multiplication.")
    c.a("concasseur", "Le concasseur", "mekanism:crusher", "boitier", 1, "Pour broyer, réduire, recycler.")
    c.a("solaire", "Le panneau solaire", "mekanismgenerators:solar_generator", "generateur", 1,
        "L'énergie du Soleil, littéralement.")
    c.a("purification", "La chambre de purification", "mekanism:purification_chamber", "enrichissement", 2,
        "Avec de l'oxygène, un minerai donne trois lingots.")
    c.a("circuit_avance", "Le circuit avancé", ("mekanism:advanced_control_circuit", 4), "circuit", 1, "Le palier suivant.")
    c.a("injection", "La chambre d'injection chimique", "mekanism:chemical_injection_chamber", ["purification", "circuit_avance"], 2,
        "Quatre lingots par minerai. Les mineurs pleurent de joie.")
    c.a("dissolution", "La chaîne complète", ["mekanism:chemical_dissolution_chamber", "mekanism:chemical_washer",
                                              "mekanism:chemical_crystallizer"], "injection", 3,
        "Cinq lingots par minerai. Le sommet du traitement des minerais.")
    c.a("disassembleur", "Le désassembleur atomique", "mekanism:atomic_disassembler", "circuit_avance", 2,
        "Une pioche, une hache, une pelle et une épée en un seul outil électrique.")
    c.a("jetpack", "Le jetpack", "mekanism:jetpack", "circuit_avance", 2, "Rempli d'hydrogène, il t'emmène dans les airs.")
    c.a("mineur", "Le mineur numérique", "mekanism:digital_miner", ["dissolution", "cube"], 3,
        "Il creuse un immense trou à ta place, et ne garde que ce que tu veux.")
    c.a("circuit_elite", "Le circuit d'élite", ("mekanism:elite_control_circuit", 2), "circuit_avance", 2, "Toujours plus haut.")
    c.a("circuit_ultime", M.SOL + "Le circuit ultime", "mekanism:ultimate_control_circuit", "circuit_elite", 3,
        "Le cerveau des machines les plus puissantes.")
    c.a("mekasuit", M.SOL + "La MekaSuit", ["mekanism:mekasuit_helmet", "mekanism:mekasuit_bodyarmor",
                                             "mekanism:mekasuit_pants", "mekanism:mekasuit_boots"], ["circuit_ultime", "jetpack"], 4,
        "L'armure la plus avancée de Mekanism. Avec elle, plus rien ne t'arrête.")
    return c


def ae2(M):
    c = _ch(M, "ae2", "soleil", "Applied Energistics 2", "ae2:controller",
            "Le stockage numérique : tous tes objets dans un seul terminal.")
    c.a("certus", "Le quartz certus", ("ae2:certus_quartz_crystal", 8), (), 1,
        "Un cristal qui pousse... si on l'aide un peu.|Les géodes de certus se trouvent sous terre, comme les géodes d'améthyste.")
    c.a("chargeur", "Le chargeur", "ae2:charger", "certus", 1, "Un peu d'énergie, et le certus se charge.")
    c.a("fluix", "Le cristal de fluix", ("ae2:fluix_crystal", 8), "chargeur", 1,
        "Certus chargé, redstone et quartz du Nether, jetés dans l'eau.")
    c.a("inscripteur", "L'inscripteur", "ae2:inscriber", "certus", 2,
        "La machine qui grave les circuits.|Les presses d'inscription se trouvent dans les météorites.")
    c.a("processeurs", "Les trois processeurs", ["ae2:logic_processor", "ae2:calculation_processor", "ae2:engineering_processor"],
        "inscripteur", 2, "Logique, calcul, ingénierie : les cerveaux de ton réseau.")
    c.a("cable", "Les câbles de fluix", ("ae2:fluix_glass_cable", 16), "fluix", 1, "Le système nerveux du réseau.")
    c.a("terminal", "Le terminal", "ae2:terminal", ["processeurs", "cable"], 1, "La fenêtre sur tout ton stockage.")
    c.a("lecteur", "Le lecteur ME", "ae2:drive", "processeurs", 1, "Il accueille les cellules de stockage.")
    c.a("cellule", "Une cellule de 1k", "ae2:item_storage_cell_1k", "lecteur", 1, "Petite, mais c'est un début.")
    c.a("reseau", M.SOL + "Ton premier réseau", M.t_check("Mon réseau marche"), ["terminal", "cellule"], 3,
        "Un lecteur, une cellule, un terminal, de l'énergie : tous tes objets au même endroit.")
    c.a("controleur", "Le contrôleur", "ae2:controller", "reseau", 2, "Pour les grands réseaux, avec beaucoup de canaux.")
    c.a("terminal_craft", "Le terminal d'artisanat", "ae2:crafting_terminal", "reseau", 1, "Fabrique directement avec ce qui est stocké.")
    c.a("bus", "Bus d'import et d'export", ["ae2:import_bus", "ae2:export_bus"], "reseau", 1, "Le réseau aspire et recrache les objets.")
    c.a("cellule_64k", "Une cellule de 64k", "ae2:item_storage_cell_64k", "cellule", 2, "Beaucoup, beaucoup de place.")
    c.a("assembleur", "L'assembleur moléculaire", ["ae2:molecular_assembler", "ae2:pattern_provider", ("ae2:blank_pattern", 4)],
        "terminal_craft", 2, "Il fabrique tout seul, selon tes schémas.")
    c.a("cpu", "Le processeur d'artisanat", ["ae2:crafting_unit", "ae2:crafting_accelerator"], "assembleur", 2,
        "Il organise les grandes commandes, étape par étape.")
    c.a("autocraft", M.SOL + "L'autocraft", M.t_check("Je demande, il fabrique"), "cpu", 3,
        "Tu demandes 64 circuits, le réseau s'occupe de tout. Le rêve.")
    c.a("sans_fil", "Le terminal sans fil", "ae2:wireless_terminal", "autocraft", 2, "Ton réseau dans ta poche.")
    c.a("singularite", "La singularité", "ae2:singularity", "autocraft", 3,
        "De la matière si compressée qu'elle tord l'espace. Elle servira pour l'Éternité.")
    return c


def immersive(M):
    c = _ch(M, "immersive", "soleil", "Immersive Engineering", "immersiveengineering:hammer",
            "De grandes machines à plusieurs blocs, au charme industriel.", True)
    c.a("marteau", "Le marteau d'ingénieur", "immersiveengineering:hammer", (), 1,
        "L'outil qui assemble les grandes machines.|Construis la structure, puis frappe le bloc central avec le marteau.")
    c.a("manuel", "Le manuel de l'ingénieur", "immersiveengineering:manual", (), 1, "Toutes les structures y sont dessinées.")
    c.a("four_coke", "Le four à coke", ("immersiveengineering:cokebrick", 27), "marteau", 1, "27 briques pour un four qui cuit le charbon.")
    c.a("coke", "Le coke et la créosote", ("immersiveengineering:coal_coke", 16), "four_coke", 1, "Un charbon plus pur, et une huile qui sent fort.")
    c.a("bois_traite", "Le bois traité", ("immersiveengineering:treated_wood_horizontal", 16), "coke", 1,
        "Des planches imprégnées de créosote. Indestructibles ou presque.")
    c.a("haut_fourneau", "Le haut-fourneau", ("immersiveengineering:blastbrick", 27), "coke", 1, "Il transforme le fer en acier.")
    c.a("acier", "L'acier", ("immersiveengineering:ingot_steel", 8), "haut_fourneau", 2, "La base de toute l'ingénierie.")
    c.a("moulin", "Moulin à vent et roue à eau", ["immersiveengineering:windmill", "immersiveengineering:watermill"], "bois_traite", 1,
        "La nature produit l'énergie, la dynamo la transforme.")
    c.a("dynamo", "La dynamo", "immersiveengineering:dynamo", "moulin", 1, "La rotation devient électricité.")
    c.a("fils", "Les fils de cuivre", ("immersiveengineering:wirecoil_copper", 4), "dynamo", 1,
        "Des câbles suspendus entre des connecteurs. Comme dans les vieux villages.")
    c.a("condensateur", "Le condensateur", "immersiveengineering:capacitor_lv", "fils", 1, "De l'énergie en réserve.")
    c.a("ingenierie", "Les blocs d'ingénierie", ["immersiveengineering:light_engineering", "immersiveengineering:heavy_engineering"],
        "acier", 2, "Les pièces des grandes machines : broyeur, presse, raffinerie...")
    c.a("etabli", "L'établi de l'ingénieur", "immersiveengineering:workbench", "acier", 1, "Pour fabriquer les outils et les armes.")
    c.a("revolver", "Le revolver", "immersiveengineering:revolver", "etabli", 2, "Six coups, et beaucoup de style.", opt=True)
    c.a("grande_machine", M.SOL + "Une grande machine", M.t_check("Ma machine tourne"), ["ingenierie", "condensateur"], 3,
        "Broyeur, presse métallique ou excavatrice : construis-en une et regarde-la s'animer.")
    return c


def pneumaticcraft(M):
    c = _ch(M, "pneumaticcraft", "soleil", "PneumaticCraft", "pneumaticcraft:pressure_tube",
            "La puissance de l'air comprimé : tubes, chambres de pression et drones.", True)
    c.a("fer_comprime", "Le fer comprimé", ("pneumaticcraft:ingot_iron_compressed", 8), (), 1,
        "Fais exploser du fer avec de la TNT. Oui, vraiment.|Jette des lingots au sol et fais exploser de la TNT à côté.")
    c.a("compresseur", "Le compresseur à air", "pneumaticcraft:air_compressor", "fer_comprime", 1, "Il brûle du combustible et comprime l'air.")
    c.a("tube", "Les tubes de pression", ("pneumaticcraft:pressure_tube", 16), "compresseur", 1, "L'air circule, la pression monte.")
    c.a("jauge", "Le manomètre", "pneumaticcraft:manometer", "tube", 1, "Pour ne jamais dépasser la pression de rupture.")
    c.a("chambre", "La chambre de pression", [("pneumaticcraft:pressure_chamber_wall", 20), "pneumaticcraft:pressure_chamber_valve"],
        "tube", 2, "Sous pression, les objets se transforment.")
    c.a("plastique", "Le plastique", ("pneumaticcraft:plastic", 8), "chambre", 1, "Le matériau de toute l'électronique.")
    c.a("circuit", "Le circuit imprimé", "pneumaticcraft:printed_circuit_board", "plastique", 2,
        "Gravé à l'acide, assemblé avec soin. La base des drones.")
    c.a("raffinerie", "La raffinerie", "pneumaticcraft:refinery", "chambre", 2, "Le pétrole devient diesel, kérosène, essence.")
    c.a("drone", M.SOL + "Le drone", ["pneumaticcraft:drone", "pneumaticcraft:programmer"], "circuit", 3,
        "Un petit robot volant que tu programmes toi-même. Il travaille pendant que tu dors.")
    c.a("casque", "Le casque pneumatique", "pneumaticcraft:pneumatic_helmet", "circuit", 2,
        "Il voit les minerais, les monstres et les objets à travers les murs.", opt=True)
    return c


def energie(M):
    c = _ch(M, "energie", "soleil", "Énergie", "powah:energizing_orb",
            "Powah et Extreme Reactors : beaucoup, beaucoup d'énergie.", True)
    c.a("orbe", "L'orbe énergisant", "powah:energizing_orb", (), 1,
        "Des tiges autour, des objets dedans : l'énergie les transforme.")
    c.a("tige", "La tige énergisante", ("powah:energizing_rod_starter", 4), "orbe", 1, "Plus il y a de tiges, plus ça va vite.")
    c.a("pate", "La pâte diélectrique", ("powah:dielectric_paste", 16), (), 1, "Le liant de toutes les machines de Powah.")
    c.a("cellule", "La cellule d'énergie", "powah:energy_cell_starter", "pate", 1, "Pour stocker.")
    c.a("solaire", "Le panneau solaire de Powah", "powah:solar_panel_starter", "pate", 1, "Encore le Soleil, toujours le Soleil.")
    c.a("thermo", "Le générateur thermique", "powah:thermo_generator_starter", "pate", 1, "De la lave et de la glace, et c'est parti.")
    c.a("reacteur_powah", "Le réacteur de Powah", ("powah:reactor_starter", 36), ["orbe", "thermo"], 2, "Un gros bloc d'énergie, à refroidir avec soin.")
    c.a("yellorium", "Le yellorium", ("bigreactors:yellorium_ingot", 8), (), 1,
        "Un métal radioactif jaune. Ne le mange pas.|On le trouve sous terre ; il alimente les réacteurs d'Extreme Reactors.")
    c.a("reacteur", M.SOL + "Le grand réacteur", ["bigreactors:basic_reactorcontroller", ("bigreactors:basic_reactorcasing", 26),
                                                ("bigreactors:basic_reactorfuelrod", 1)], "yellorium", 3,
        "Un réacteur à fission, à construire bloc par bloc. Son énergie alimente toute une base.")
    return c


def etoiles(M):
    c = _ch(M, "etoiles", "soleil", "Vers les étoiles", "ad_astra:tier_1_rocket",
            "Ad Astra : fusées, combinaisons spatiales, la Lune et les planètes.")
    c.a("acier", "L'acier d'Ad Astra", ("ad_astra:steel_ingot", 16), (), 1, "Du fer chauffé avec du charbon, dans un four... ou ailleurs.")
    c.a("compresseur", "Le compresseur", "ad_astra:compressor", "acier", 1, "Il fabrique les plaques des fusées.")
    c.a("etabli", "L'établi de la NASA", "ad_astra:nasa_workbench", "compresseur", 2, "Toutes les fusées naissent ici.")
    c.a("raffinerie", "La raffinerie de carburant", "ad_astra:fuel_refinery", "compresseur", 1, "Du pétrole, et le voilà prêt à brûler.")
    c.a("oxygene", "Le chargeur d'oxygène", "ad_astra:oxygen_loader", "compresseur", 1, "Dans l'espace, pas d'air. Il faut en emporter.")
    c.a("combinaison", "La combinaison spatiale", ["ad_astra:space_helmet", "ad_astra:space_suit", "ad_astra:space_pants",
                                                   "ad_astra:space_boots"], "oxygene", 2, "Remplie d'oxygène, elle te garde en vie.")
    c.a("fusee", M.SOL + "La fusée de palier 1", "ad_astra:tier_1_rocket", ["etabli", "raffinerie"], 3,
        "Le compte à rebours commence. 3... 2... 1...")
    c.a("lune", "La Lune", M.t_dim("ad_astra:moon", "ad_astra:moon_globe"), ["fusee", "combinaison"], 3,
        "Tu marches là où la lune brille la nuit. La Voie de la Lune prend un autre sens.")
    c.a("desh", "Le desh", ("ad_astra:desh_ingot", 8), "lune", 1, "Le métal de la Lune.")
    c.a("fusee2", "La fusée de palier 2", "ad_astra:tier_2_rocket", "desh", 2, "Plus loin, plus fort.")
    c.a("mars", "Mars", M.t_dim("ad_astra:mars", "ad_astra:mars_globe"), "fusee2", 3, "La planète rouge. Poussiéreuse, mais si belle.")
    c.a("ostrum", "L'ostrum", ("ad_astra:ostrum_ingot", 8), "mars", 1, "Le métal de Mars.")
    c.a("fusee3", "La fusée de palier 3", "ad_astra:tier_3_rocket", "ostrum", 2, "Vers les planètes brûlantes.")
    c.a("venus", "Vénus", M.t_dim("ad_astra:venus", "ad_astra:venus_globe"), "fusee3", 3, "Une planète de feu, sous des pluies acides.")
    c.a("calorite", "La calorite", ("ad_astra:calorite_ingot", 8), "venus", 1, "Le métal de Vénus. Il brûle encore.")
    c.a("fusee4", "La fusée de palier 4", "ad_astra:tier_4_rocket", "calorite", 2, "La plus grande de toutes.")
    c.a("glacio", M.SOL + "Glacio", M.t_dim("ad_astra:glacio", "ad_astra:glacio_globe"), "fusee4", 4,
        "Une planète gelée, autour d'une autre étoile. Tu es allé plus loin que le Soleil lui-même.")
    return c


# =================================================================== VOIE DE LA LUNE
def ars_nouveau(M):
    c = _ch(M, "ars_nouveau", "lune", "Ars Nouveau", "ars_nouveau:novice_spell_book",
            "Sorts, glyphes, familiers : la magie qu'on écrit soi-même.")
    c.a("grimoire", "Le grimoire du novice", "ars_nouveau:novice_spell_book", (), 1,
        "Ton premier livre de sorts. Les pages sont encore presque vides.|Le livre « Worn Notebook » explique tout le mod.")
    c.a("gemme", "Les gemmes de source", ("ars_nouveau:source_gem", 8), (), 1,
        "De l'améthyste imprégnée de magie.|L'imprégnation se fait dans la chambre d'imprégnation.")
    c.a("chambre", "La chambre d'imprégnation", "ars_nouveau:imbuement_chamber", "gemme", 1, "Elle charge les objets de source.")
    c.a("table", "La table du scribe", "ars_nouveau:scribes_table", "grimoire", 1, "Pour fabriquer de nouveaux glyphes et enrichir tes sorts.")
    c.a("jarre", "La jarre de source", "ars_nouveau:source_jar", "gemme", 1, "La source se stocke ici, prête à servir.")
    c.a("sourcelink", "Un lien de source", "ars_nouveau:agronomic_sourcelink", "jarre", 1,
        "Les plantes qui poussent autour produisent de la source.")
    c.a("appareil", "L'appareil d'enchantement", ["ars_nouveau:enchanting_apparatus", ("ars_nouveau:arcane_pedestal", 4)],
        ["chambre", "jarre"], 2, "Des socles autour, un objet au centre : la grande magie commence.")
    c.a("grimoire2", "Le grimoire de l'apprenti", "ars_nouveau:apprentice_spell_book", "appareil", 2, "Des sorts plus longs, plus puissants.")
    c.a("robe", "La tenue du sorcier", ["ars_nouveau:sorcerer_hood", "ars_nouveau:sorcerer_robes"], "appareil", 1,
        "Plus de source, plus vite rechargée. Et c'est élégant.")
    c.a("familier", "Un compagnon : le Starbuncle", "ars_nouveau:starbuncle_charm", "appareil", 1,
        "Un petit être tout doux qui transporte les objets d'un coffre à l'autre.")
    c.a("wixie", "Un compagnon : la Wixie", "ars_nouveau:wixie_charm", "familier", 1, "Elle fabrique des objets et des potions toute seule.")
    c.a("brasero", "Le brasero rituel", "ars_nouveau:ritual_brazier", "appareil", 2, "Les rituels changent le temps, la nuit, les saisons.")
    c.a("grimoire3", M.LUNE + "Le grimoire de l'archimage", "ars_nouveau:archmage_spell_book", "grimoire2", 3,
        "Le livre des plus grands mages. La lune elle-même t'écoute.")
    return c


def botania(M):
    c = _ch(M, "botania", "lune", "Botania", "botania:lexicon",
            "La magie des fleurs : le mana, les fleurs fonctionnelles et le chemin vers Alfheim.")
    c.a("lexique", "Le Lexica Botania", "botania:lexicon", (), 1, "Le livre qui explique tout Botania. Lis-le, vraiment.")
    c.a("petales", "Des pétales", M.t_tag("botania:petals", 16, "botania:white_petal", "16 pétales mystiques"), (), 1,
        "Les fleurs mystiques poussent partout. Avec de la poudre d'os, elles donnent des pétales.")
    c.a("apothicaire", "L'apothicaire à pétales", "botania:apothecary_default", "petales", 1,
        "Rempli d'eau, il transforme les pétales en fleurs fonctionnelles.")
    c.a("marguerite", "La marguerite pure", "botania:pure_daisy", "apothicaire", 1,
        "Pose de la pierre et du bois autour : ils deviennent de la roche et du bois vivants.")
    c.a("vivant", "Roche et bois vivants", [("botania:livingrock", 16), ("botania:livingwood_log", 16)], "marguerite", 1,
        "Les matériaux de base de Botania.")
    c.a("diffuseur", "Le diffuseur de mana", "botania:mana_spreader", "vivant", 1, "Il envoie le mana en rayons.")
    c.a("bassin", "Le bassin de mana", "botania:mana_pool", "vivant", 2, "Le cœur de toute installation de Botania.")
    c.a("fleur", "Une fleur qui produit du mana", "botania:endoflame", "apothicaire", 1,
        "L'endoflamme brûle du combustible pour faire du mana.")
    c.a("manasteel", "L'acier de mana", ("botania:manasteel_ingot", 8), "bassin", 1, "Du fer trempé dans le mana.")
    c.a("perle", "Perle et diamant de mana", ["botania:mana_pearl", "botania:mana_diamond"], "manasteel", 1, "Des pierres chargées de magie.")
    c.a("autel", "L'autel runique", "botania:runic_altar", "perle", 2, "Pour graver les runes des éléments.")
    c.a("runes", "Les quatre éléments", ["botania:rune_water", "botania:rune_fire", "botania:rune_earth", "botania:rune_air"], "autel", 2,
        "Eau, feu, terre, air. La base de toute la magie runique.")
    c.a("terrasteel", M.LUNE + "L'acier de terre", "botania:terrasteel_ingot", "runes", 3,
        "Sur la plaque d'agglomération terrestre, trois matériaux fusionnent sous un torrent de mana.")
    c.a("alfheim", "Le portail d'Alfheim", "botania:alfheim_portal", "terrasteel", 2,
        "Les elfes acceptent les échanges... à leurs conditions.")
    c.a("elementium", "L'elementium", ("botania:elementium_ingot", 8), "alfheim", 1, "Le métal des elfes.")
    c.a("gaia", M.LUNE + "Le gardien de Gaïa", M.kill("botania:doppleganger", 1, "botania:gaia_ingot"), "elementium", 4,
        "L'épreuve ultime de Botania : affronter ton propre reflet. Viens bien préparé.")
    return c


def malum(M):
    c = _ch(M, "malum", "lune", "Malum", "malum:encyclopedia_arcana",
            "Âmes et esprits : la magie sombre qui se récolte sur les créatures.", True)
    c.a("faux", "La faux grossière", "malum:crude_scythe", (), 1,
        "Une faux qui libère l'esprit des créatures.|Les monstres tués à la faux laissent des esprits.")
    c.a("esprits", "Des esprits", [M.t_tag("malum:aspected_spirits", 16, "malum:sacred_spirit", "16 esprits")], "faux", 1,
        "Sacrés, sinistres, aériens, terrestres... Chaque créature a le sien.")
    c.a("autel", "L'autel des esprits", "malum:spirit_altar", "esprits", 2, "Il infuse les esprits dans la matière.")
    c.a("runewood", "Le bois runique", ("malum:runewood_log", 16), (), 1, "Un arbre qui pousse près des esprits.")
    c.a("acier", "L'acier imprégné d'âme", ("malum:soul_stained_steel_ingot", 4), "autel", 1, "Un métal qui garde un peu de chaque âme.")
    c.a("or", "L'or sacré", ("malum:hallowed_gold_ingot", 4), "autel", 1, "Un or béni par les esprits.")
    c.a("jarre", "La jarre à esprits", "malum:spirit_jar", "or", 1, "Pour garder les esprits sous la main.")
    c.a("creuset", "Le creuset des esprits", "malum:spirit_crucible", ["acier", "or"], 2, "Il améliore les objets avec les esprits.")
    c.a("rituel", M.LUNE + "Le bloc d'acier d'âme", "malum:block_of_soul_stained_steel", "creuset", 3,
        "Neuf lingots chargés d'âmes. Tu maîtrises la magie des esprits.")
    return c


def forbidden(M):
    c = _ch(M, "forbidden", "lune", "Forbidden et Arcanus", "forbidden_arcanus:hephaestus_forge",
            "Forges anciennes, reliques et métaux interdits.", True)
    c.a("cristal", "Le cristal arcanique", ("forbidden_arcanus:arcane_crystal", 4), (), 1,
        "Un cristal qui pulse doucement, caché dans la roche.")
    c.a("poussiere", "La poussière arcanique", ("forbidden_arcanus:arcane_crystal_dust", 8), "cristal", 1, "Broyé, le cristal devient poudre de magie.")
    c.a("runes", "Les runes", ("forbidden_arcanus:rune", 4), (), 1, "Des pierres gravées qui se trouvent dans les profondeurs.")
    c.a("forge", "La forge d'Héphaïstos", "forbidden_arcanus:hephaestus_forge", ["poussiere", "runes"], 2,
        "Une forge où les dieux eux-mêmes auraient travaillé.|Elle sert aux rituels de transformation.")
    c.a("deorum", "Le deorum", ("forbidden_arcanus:deorum_ingot", 4), "forge", 1, "Un or divin, forgé dans les rituels.")
    c.a("clibano", "Le four de Clibano", "forbidden_arcanus:clibano_core", "deorum", 1, "Un four alimenté aux âmes.")
    c.a("stellarite", M.LUNE + "La stellarite", "forbidden_arcanus:stellarite_piece", "forge", 3,
        "Un éclat d'étoile, tombé il y a très longtemps.")
    return c


def embers(M):
    c = _ch(M, "embers", "lune", "Embers", "embers:ember_crystal",
            "L'énergie des braises anciennes, héritée d'une civilisation disparue.", True)
    c.a("eclat", "Les éclats de braise", ("embers:ember_shard", 8), (), 1,
        "De petits cristaux chauds, trouvés dans les ruines et dans le minerai de braise.")
    c.a("caminite", "La caminite", ("embers:caminite_brick", 16), (), 1, "L'argile qui résiste à la chaleur des braises.")
    c.a("activateur", "L'activateur de braises", "embers:ember_activator", ["eclat", "caminite"], 2, "Il libère l'énergie des cristaux.")
    c.a("fondoir", "Le fondoir", "embers:melter", "activateur", 1, "Les minerais deviennent du métal liquide.")
    c.a("emboutisseuse", "L'emboutisseuse", "embers:stamper", "fondoir", 1, "Le métal liquide prend forme.")
    c.a("dawnstone", "La pierre d'aube", ("embers:dawnstone_ingot", 8), "emboutisseuse", 2,
        "Un alliage couleur de lever du jour. Même la Lune a besoin d'un peu d'aube.")
    c.a("marteau", "Le marteau du bricoleur", "embers:tinker_hammer", "emboutisseuse", 1, "Pour améliorer les outils avec des braises.")
    c.a("cristal", M.LUNE + "Le cristal de braise", ("embers:ember_crystal", 4), "dawnstone", 3,
        "Un cristal plein de chaleur ancienne.")
    return c


def hexerei(M):
    c = _ch(M, "hexerei", "lune", "Hexerei", "hexerei:mixing_cauldron",
            "Sorcellerie des bois : chaudrons, herbes et balais volants.", True)
    c.a("chaudron", "Le chaudron de mélange", "hexerei:mixing_cauldron", (), 1, "Une sorcière sans chaudron, ça n'existe pas.")
    c.a("herbes", "Les herbes de sorcière", [("hexerei:mandrake_root", 4), ("hexerei:belladonna_flowers", 4)], (), 1,
        "Mandragore et belladone poussent dans les marais et les forêts sombres.")
    c.a("livre", "Le livre des ombres", "hexerei:book_of_shadows", "chaudron", 1, "Tout le savoir de la sorcellerie.")
    c.a("balai", M.LUNE + "Le balai volant", "hexerei:mahogany_broom", ["chaudron", "herbes"], 3,
        "Sous la pleine lune, un balai qui vole. Que demander de plus ?")
    return c
