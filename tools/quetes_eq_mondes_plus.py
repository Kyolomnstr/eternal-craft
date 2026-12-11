"""Suites ajoutees en 0.9.0 aux chapitres trop courts (mondes, biomes, eternite), avec plus() : les quetes
existantes ne changent pas, des sections s'ajoutent a la fin. Voir quetes.py pour l'API."""


def _undergarden(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    ug = lambda *noms: ["undergarden:" + n for n in noms]
    c.sec("Camper sous terre", "Camping Underground")
    c.a("torche_eclat", "La torche d'éclats", "The Shard Torch", ("undergarden:shard_torch", 16), "utheric", 1,
        "Elle ne fait pas qu'éclairer : elle blesse les créatures corrompues qui s'approchent.",
        "It does more than light the way: it hurts corrupted creatures that come close.")
    c.a("lanterne", "Les lanternes d'en bas", "Lanterns from Below", ug("cloggrum_lantern", "shard_o_lantern", "gloom_o_lantern"), "torche_eclat", 1,
        "Trois façons de ne plus se cogner.", "Three ways to stop bumping into things.", opt=True)
    c.a("lit_roche", "Un lit de roche", "A Bed of Stone", "undergarden:depthrock_bed", "torche_eclat", 1,
        "Dur, froid, mais c'est un lit.", "Hard and cold, but it's a bed.")
    c.a("graines", "Le potager sans soleil", "A Garden Without Sun", ug("gloomgourd_seeds", "underbeans"), "lit_roche", 1,
        "Deux cultures qui se passent très bien de lumière.", "Two crops that do just fine without light.")
    c.a("haricots", "Les haricots grillés", "Roasted Underbeans", ("undergarden:roasted_underbeans", 8), "graines", 1,
        "Le repas du mineur perdu.", "The lost miner's meal.")
    c.a("ragouts", "Les trois ragoûts", "The Three Stews", ug("bloody_stew", "inky_stew", "indigo_stew"), "graines", 2,
        "Un champignon par ragoût. Celui d'encre tache les dents.", "One mushroom per stew. The ink one stains your teeth.")
    c.a("grillades", "La chasse du soir", "The Evening Hunt", ug("dweller_steak", "gloomper_leg", "cooked_gwibling"), "lit_roche", 1,
        "Trois viandes que personne ne connaît à la surface.", "Three meats nobody knows on the surface.")
    c.a("arbres", "Les pousses de l'ombre", "Saplings of the Shade", ug("smogstem_sapling", "wigglewood_sapling", "grongle_sapling"), "lit_roche", 1,
        "Ramènes-en une à la surface, elle fera parler les voisins.", "Bring one back to the surface and the neighbours will talk.")
    c.sec("Les forges du dessous", "Forges Below")
    c.a("outils_bas", "Forgé dans le noir", "Forged in the Dark", "undergarden:froststeel_pickaxe", "froststeel", 2,
        "Cloggrum, acier de givre, uthérium, métal oublié : quatre matériaux, quatre caractères.",
        "Cloggrum, froststeel, utherium, forgotten metal: four materials, four tempers.")
    c.grid("outils_bas", "o", ug(*[f"{m}_{o}" for m in ("cloggrum", "froststeel", "utherium", "forgotten")
                                   for o in ("sword", "pickaxe", "axe", "shovel", "hoe")]), cols=5, butin="forge_2", choix="choix_forge_2")
    c.a("armures_bas", "Habillé pour les profondeurs", "Dressed for the Deep", "undergarden:utherium_chestplate", "outils_bas", 2,
        "Trois armures complètes, et celle des anciens qu'on ne fabrique pas.", "Three full sets, and the ancients' one that can't be crafted.")
    c.grid("armures_bas", "a", ug(*[f"{m}_{p}" for m in ("cloggrum", "froststeel", "utherium")
                                    for p in ("helmet", "chestplate", "leggings", "boots")],
                                  "ancient_helmet", "ancient_chestplate", "ancient_leggings", "masticated_chestplate"), cols=4, butin="forge_2", choix="choix_forge_2")
    c.a("disques_bas", "La musique des cavernes", "Music of the Caverns", "undergarden:music_disc_mammoth", "regalium", 2,
        "Cinq disques que seule l'Undergarden connaît.", "Five discs only the Undergarden knows.", opt=True)
    c.grid("disques_bas", "d", ug("music_disc_mammoth", "music_disc_limax_maximus", "music_disc_relict", "music_disc_gloomper_anthem",
                                  "music_disc_gloomper_secret"), cols=5, butin="butin_musique", choix="choix_recueil")


def _bumblezone(M, c):
    bz = lambda *noms: ["the_bumblezone:" + n for n in noms]
    c.sec("La garde-robe de l'abeille", "The Bee's Wardrobe")
    c.a("casque_sans_dard", "Le casque sans dard", "The Stingless Helmet", "the_bumblezone:stingless_bee_helmet_1", (), 2,
        "Complète la tenue, et les abeilles te prendront presque pour l'une des leurs.",
        "Complete the outfit and the bees will almost take you for one of their own.")
    c.grid("casque_sans_dard", "t", bz("stingless_bee_helmet_2", "bumble_bee_chestplate_2", "honey_bee_leggings_2", "carpenter_bee_boots_2",
                                       "bumble_bee_chestplate_trans_1", "bumble_bee_chestplate_trans_2"), cols=3, butin="butin_ruche", choix="choix_equinoxe")
    c.a("chapeau_fleur", "Le chapeau de fleurs", "The Flower Headwear", "the_bumblezone:flower_headwear", "casque_sans_dard", 1,
        "Discret ? Non. Apprécié des abeilles ? Oui.", "Discreet? No. Popular with bees? Yes.")
    c.a("bouclier_cristal", "Le bouclier de cristal", "The Crystal Shield", "the_bumblezone:honey_crystal_shield", "casque_sans_dard", 1,
        "Du miel durci au point d'arrêter une épée.", "Honey hardened enough to stop a sword.")
    c.a("canon_cristal", "Le canon à cristaux", "The Crystal Cannon", "the_bumblezone:crystal_cannon", "bouclier_cristal", 2,
        "Le canon à abeilles était gentil. Celui-ci, non.", "The bee cannon was kind. This one isn't.")
    c.a("mallette", "La mallette bourdonnante", "The Buzzing Briefcase", "the_bumblezone:buzzing_briefcase", "canon_cristal", 2,
        "Des abeilles en voyage d'affaires.", "Bees on a business trip.")
    c.sec("La ruche et ses trésors", "The Hive and Its Treasures")
    c.a("fleur_cristal", "La fleur cristalline", "The Crystalline Flower", "the_bumblezone:crystalline_flower", (), 2,
        "Elle boit ton expérience et te rend des enchantements.", "It drinks your experience and gives back enchantments.")
    c.a("couvain", "Le couvain", "The Brood", "the_bumblezone:honeycomb_brood_block", "fleur_cristal", 1,
        "Une larve par alvéole. Nourris-les, elles s'en souviendront.", "One larva per cell. Feed them and they will remember.")
    c.a("cocon", "Le cocon de miel", "The Honey Cocoon", "the_bumblezone:honey_cocoon", "couvain", 1,
        "On y cache ce qu'on veut garder au sec.", "A hiding place for whatever must stay dry.")
    c.a("cire_gravee", "Les cires gravées", "Carved Waxes", "the_bumblezone:carvable_wax", "cocon", 1,
        "Les ouvrières ont du goût.", "The worker bees have taste.", opt=True)
    c.grid("cire_gravee", "c", bz("carvable_wax_wavy", "carvable_wax_flower", "carvable_wax_diamond", "carvable_wax_chains",
                                  "carvable_wax_music", "carvable_wax_grate"), cols=6, butin="butin_ruche", choix="choix_recueil")
    c.a("sept_essences", "Les essences de la ruche", "Essences of the Hive", "the_bumblezone:essence_life", "fleur_cristal", 3,
        "Vie, calme, savoir, rayonnement, colère, continuité : chaque essence se gagne dans une épreuve.",
        "Life, calming, knowing, radiance, raging, continuity: each essence is won in a trial.")
    c.grid("sept_essences", "e", bz("essence_life", "essence_calming", "essence_knowing", "essence_radiance", "essence_raging", "essence_continuity"),
           cols=3, butin="butin_equinoxe_epique", choix="choix_equinoxe")
    c.a("disques_ruche", "Le juke-box de la ruche", "The Hive Jukebox", "the_bumblezone:music_disc_bee_ware_of_the_temple", "cocon", 2,
        "Quatorze disques, et pas un seul sans jeu de mots.", "Fourteen discs, and not a single one without a pun.", opt=True)
    c.grid("disques_ruche", "d", bz(*["music_disc_" + d for d in (
        "a_last_first_last", "bee_laxing_with_the_hom_bees", "bee_ware_of_the_temple", "beenna_box", "drowning_in_despair", "hive_speed_beepop",
        "honey_bee_rat_faced_boy", "knowing_renren", "la_bee_da_loca", "life_renren", "perzzona_hive", "radiance_renren",
        "rivers_of_honey_moserao", "string_like_a_bee")]), cols=7, butin="butin_musique", choix="choix_recueil")
    c.a("bannieres_ruche", "Les étendards de la colonie", "Banners of the Colony", "the_bumblezone:banner_pattern_bee", "cocon", 1,
        "Pour que tout le monde sache de quel côté tu es.", "So everyone knows whose side you're on.", opt=True)
    c.grid("bannieres_ruche", "b", bz(*["banner_pattern_" + b for b in (
        "arrows", "bee", "eyes", "honeycombs", "peace", "pluses", "sun", "swords")]), cols=4, butin="butin_ruche", choix="choix_recueil")


def _profondeurs(M, c):
    dd = lambda *noms: ["deeperdarker:" + n for n in noms]
    c.sec("Vivre dans l'Otherside", "Living in the Otherside")
    c.a("bois_echo", "Le bois d'écho", "Echo Wood", [("deeperdarker:echo_log", 16), "deeperdarker:echo_sapling"], "ardoise", 1,
        "Un arbre blanc qui pousse là où plus rien ne chante.", "A white tree growing where nothing sings anymore.")
    c.a("floraison", "Les cavernes en fleurs", "The Blooming Caverns", dd("blooming_sculk_stone", "glowing_flowers", "lily_flower"), "bois_echo", 1,
        "Même le sculk a son printemps.", "Even the sculk has its spring.")
    c.a("baies_floraison", "Les baies en fleur", "Bloom Berries", ("deeperdarker:bloom_berries", 8), "floraison", 1,
        "Le seul goûter des environs.", "The only snack around.")
    c.a("ambre", "L'ambre cristallisé", "Crystallized Amber", "deeperdarker:crystallized_amber", "floraison", 2,
        "Quelque chose dort à l'intérieur. Souvent un trésor, parfois non.", "Something sleeps inside. Often treasure, sometimes not.")
    c.a("gelee_glace", "Le nénuphar de glace", "The Ice Lily", "deeperdarker:ice_lily", "floraison", 1,
        "Il flotte sur une eau où rien ne nage.", "It floats on water where nothing swims.", opt=True)
    c.a("crasse", "La crasse de sculk", "Sculk Grime", ("deeperdarker:grime_ball", 8), "bois_echo", 1,
        "Ça colle, ça brille un peu, et ça fait de bonnes briques.", "It sticks, it glows a little, and it makes good bricks.")
    c.a("eclat_renforce", "L'éclat d'écho renforcé", "Reinforced Echo Shard", "deeperdarker:reinforced_echo_shard", "resonarium", 2,
        "Le cœur de l'équipement du Warden.", "The heart of Warden gear.")
    c.sec("L'atelier du silence", "The Workshop of Silence")
    c.a("minerais", "Les minerais de l'ombre", "Ores of the Dark", "deeperdarker:gloomslate_diamond_ore", "ardoise", 2,
        "Les mêmes métaux qu'en haut, dans une pierre qui écoute.", "The same metals as above, in a stone that listens.")
    c.grid("minerais", "m", dd(*[f"{p}_{o}_ore" for p in ("sculk_stone", "gloomslate")
                                 for o in ("coal", "copper", "iron", "gold", "redstone", "lapis", "emerald", "diamond")]),
           cols=8, butin="forge_1", choix="choix_forge_1")
    c.a("outils_resonarium", "Les outils qui résonnent", "Resonant Tools", "deeperdarker:resonarium_pickaxe", "plaque", 2,
        "Frappe la pierre : elle te répond.", "Strike the stone: it answers back.")
    c.grid("outils_resonarium", "o", dd(*[f"resonarium_{o}" for o in ("sword", "pickaxe", "axe", "shovel", "hoe", "helmet", "chestplate", "leggings", "boots")]),
           cols=5, butin="forge_2", choix="choix_forge_2")
    c.a("outils_warden", "L'héritage du Warden", "The Warden's Legacy", "deeperdarker:warden_sword", "gabarit", 3,
        "Il n'y voyait rien. Toi si, et c'est ce qui te rend plus dangereux que lui.", "It saw nothing. You do, and that makes you more dangerous than it ever was.")
    c.grid("outils_warden", "w", dd(*[f"warden_{o}" for o in ("sword", "pickaxe", "axe", "shovel", "hoe", "leggings", "boots")]),
           cols=4, butin="forge_3", choix="choix_forge_3")


def _fin(M, c):
    c.sec("Les îles endergétiques", "Endergetic Islands")
    c.a("poise", "Le bois de Poise", "Poise Wood", [("endergetic:poise_stem", 16), "endergetic:poise_bush"], "corrock", 1,
        "L'End a aussi ses forêts. Elles sentent le miel et l'orage.", "The End has forests too. They smell of honey and storms.")
    c.a("ballons", "Un bouquet de ballons", "A Bunch of Balloons", "endergetic:bolloom_balloon", "bolloom", 1,
        "Accroche-en assez à un bateau et observe.", "Tie enough of them to a boat and watch.")
    c.grid("ballons", "b", [f"endergetic:{x}_bolloom_balloon" for x in (
        "white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray", "light_gray", "cyan", "purple", "blue", "brown", "green", "red", "black")],
        cols=8, butin="butin_equinoxe_rare", choix="choix_recueil")
    c.a("ruche_puff", "Le souffle de Puff Bug", "Puff Bug Breath", ["endergetic:puffbug_bottle", "endergetic:puffbug_hive"], "poise", 1,
        "Un insecte-ballon en bouteille. Il n'est pas très content.", "A balloon bug in a bottle. It isn't very happy.")
    c.a("eumus", "L'eumus", "Eumus", ("endergetic:eumus", 16), "corrock", 1,
        "Un sol mou, creusé par les eetles.", "Soft ground, dug out by eetles.")
    c.a("oeufs_eetle", "Les œufs d'eetle", "Eetle Eggs", "endergetic:eetle_egg", "eumus", 2,
        "Cuits, ils sont délicieux. Crus, ils éclosent.", "Cooked, they're delicious. Raw, they hatch.")
    c.a("trois_corrocks", "Les trois corrocks", "The Three Corrocks", ["endergetic:overworld_corrock", "endergetic:nether_corrock", "endergetic:end_corrock_crown"],
        "corrock", 1, "Le même corail, trois mondes, trois couleurs.", "The same coral, three worlds, three colours.", opt=True)
    c.sec("Les forêts d'indigo", "The Indigo Forests")
    c.a("indigo", "Le bois céruléen", "Cerulean Wood", [("enlightened_end:cerulean_log", 16), ("enlightened_end:indigo_stem", 16)], "bismuth", 1,
        "Enlightened End : des forêts bleues et violettes au milieu du vide.", "Enlightened End: blue and purple forests in the middle of the void.")
    c.a("baies_azur", "Les fruits du vide", "Fruits of the Void", ["enlightened_end:azure_berries", "enlightened_end:frost_fruit", "enlightened_end:glow_gourd_slice"],
        "indigo", 1, "Trois fruits. Un seul est froid.", "Three fruits. Only one is cold.")
    c.a("soupe_chorus", "La soupe de chorus", "Chorus Soup", "enlightened_end:chorus_soup", "baies_azur", 1,
        "Elle ne te téléporte pas. Enfin, normalement.", "It won't teleport you. Well, normally.")
    c.a("gelee_bulles", "La gelée de bulles", "Bubble Jelly", "enlightened_end:bubble_jelly_bottle", "baies_azur", 1,
        "Ça saute, ça brille, ça se mange.", "It bounces, it glows, it's edible.", opt=True)
    c.a("totem_gel", "Le totem du gel", "The Freezing Totem", "enlightened_end:freezing_totem", "irradium", 2,
        "Pour les jours où l'End est trop chaud.", "For the days when the End is too warm.")
    c.a("helium", "L'hélium en bocal", "Helium in a Jar", ["enlightened_end:helium_jar", "enlightened_end:helium_lantern"], "irradium", 1,
        "La voix aiguë n'est pas fournie.", "Squeaky voice not included.")
    c.a("bottes_elan", "Courir dans le vide", "Running in the Void", ["enlightened_end:boost_boots_boots", "enlightened_end:dashing_leggings_leggings"], "adamantite", 2,
        "Des bottes qui te lancent, un pantalon qui te pousse.", "Boots that launch you, leggings that push you.")
    c.a("adamantite_outils", "Le métal du bout du monde", "Metal from the World's Edge", "enlightened_end:adamantite_sword", "adamantite", 3,
        "Après elle, il ne reste que l'Éternité.", "After it, only Eternity remains.")
    c.grid("adamantite_outils", "o", [f"enlightened_end:adamantite_{x}" for x in (
        "sword", "pickaxe", "axe", "shovel", "hoe", "knife", "armor_helmet", "armor_chestplate", "armor_leggings", "armor_boots")],
        cols=5, butin="forge_3", choix="choix_forge_3")


def _nether(M, c):
    c.sec("Les jardins de l'enfer", "Gardens of Hell")
    c.a("quartz_ame", "Le quartz des âmes", "Soul Quartz", ("nourished_nether:soul_quartz", 8), "quartz", 1,
        "Nourished Nether : les vallées des âmes ont leur propre quartz.", "Nourished Nether: soul valleys have their own quartz.")
    c.a("charbon_ame", "Le charbon des âmes", "Soul Coal", ("nourished_nether:soul_coal", 8), "quartz_ame", 1,
        "Il brûle bleu, et il brûle longtemps.", "It burns blue, and it burns long.")
    c.a("elixir", "L'étrange élixir", "The Strange Elixir", "nourished_nether:strange_elixir", "charbon_ame", 2,
        "Personne ne sait ce qu'il y a dedans. Bois quand même.", "Nobody knows what's in it. Drink it anyway.")
    c.a("totem_posthume", "Le totem posthume", "The Post-Mortem Totem", "nourished_nether:totem_of_post_mortem", "elixir", 2,
        "Le totem de ceux qui avaient oublié leur totem.", "The totem for those who forgot their totem.")
    c.a("reacteur", "Le réacteur du Nether", "The Nether Reactor", "nourished_nether:nether_reactor_core", "quartz_ame", 2,
        "Un souvenir d'une autre époque du jeu.", "A keepsake from another age of the game.")
    c.a("necronium_outils", "Les outils de nécronium", "Necronium Tools", "nourished_nether:necronium_pickaxe", "necronium", 2,
        "Forgés avec ce que le Nether a de plus sombre.", "Forged with the darkest thing the Nether has.")
    c.grid("necronium_outils", "o", [f"nourished_nether:necronium_{x}" for x in ("sword", "pickaxe", "axe", "shovel", "hoe")], cols=5,
           butin="forge_3", choix="choix_forge_3")
    c.sec("La cuisine du diable", "The Devil's Kitchen")
    c.a("fourneau_noir", "La cuisinière de roche noire", "The Blackstone Stove", "nethersdelight:blackstone_stove", "forteresse", 1,
        "Nether's Delight : on peut cuisiner partout, même ici.", "Nether's Delight: you can cook anywhere, even here.")
    c.a("machette", "La machette", "The Machete", "nethersdelight:iron_machete", "fourneau_noir", 1,
        "Elle découpe plus de cuir et de viande.", "It carves more leather and meat.")
    c.a("brochette", "La brochette du Nether", "The Nether Skewer", ("nethersdelight:nether_skewer", 4), "machette", 1,
        "Arpenteur et champignons, grillés sur la lave.", "Strider and mushrooms, grilled over lava.")
    c.a("ragout_arpenteur", "Le ragoût d'arpenteur", "Strider Stew", "nethersdelight:strider_moss_stew", "brochette", 1,
        "Avec un peu de mousse, pour la couleur.", "With a little moss, for colour.")
    c.a("gelee_magma", "La gélatine de magma", "Magma Gelatin", "nethersdelight:magma_gelatin", "brochette", 1,
        "Tremblante et brûlante.", "Wobbly and burning hot.", opt=True)
    c.a("compost_ame", "Le compost des âmes", "Soul Compost", "nethersdelight:soul_compost", "machette", 1,
        "Il deviendra une terre riche où tout champignon prospère.", "It will become rich soil where every mushroom thrives.")
    c.a("hoglin_farci", "Le hoglin farci", "Stuffed Hoglin", "nethersdelight:stuffed_hoglin", ["ragout_arpenteur", "hoglin"], 3,
        "Le festin qui nourrit toute une expédition.", "The feast that feeds a whole expedition.")


def _biomes(M, c):
    c.butin, c.choix = "butin_jardin", "choix_recueil"
    c.sec("Les forêts d'ailleurs", "Forests from Elsewhere")
    c.a("pepiniere_bop", "La pépinière du voyageur", "The Traveller's Nursery", "biomesoplenty:redwood_sapling", "arbres_bop", 2,
        "Une pousse par biome traversé. De quoi replanter le monde entier chez toi.", "One sapling per biome crossed. Enough to replant the whole world at home.")
    c.grid("pepiniere_bop", "s", [f"biomesoplenty:{x}_sapling" for x in POUSSES_BOP if f"biomesoplenty:{x}_sapling" in M.CONNUS], cols=7)
    c.a("quark_bois", "Les arbres en fleurs", "The Blossom Trees", "quark:blue_blossom_sapling", "pepiniere_bop", 1,
        "Quark : des forêts roses, bleues, jaunes, et l'arbre ancien des cités profondes.",
        "Quark: pink, blue and yellow forests, and the ancient tree of the deep cities.")
    c.grid("quark_bois", "s", [x for x in ("quark:blue_blossom_sapling", "quark:lavender_blossom_sapling", "quark:orange_blossom_sapling",
                                           "quark:yellow_blossom_sapling", "quark:red_blossom_sapling", "quark:ancient_sapling") if x in M.CONNUS], cols=6)
    c.sec("Cristaux et pierres rares", "Crystals and Rare Stones")
    c.a("corindons", "L'arc-en-ciel souterrain", "The Underground Rainbow", "quark:red_corundum", "argent", 2,
        "Les cavernes de corindon brillent de toutes les couleurs. Laisse un bloc : il repousse.",
        "Corundum caves glow in every colour. Leave one block: it grows back.")
    c.grid("corindons", "c", [x for x in (f"quark:{k}_corundum" for k in ("red", "orange", "yellow", "green", "blue", "indigo", "violet", "white", "black"))
                              if x in M.CONNUS], cols=9, butin="butin_equinoxe_rare")
    c.a("pierres_quark", "Le carnet du géologue", "The Geologist's Notebook", [("quark:jasper", 16), ("quark:limestone", 16)], "argent", 1,
        "Deux pierres tendres, parfaites pour un sol de salon.", "Two soft stones, perfect for a living room floor.")


POUSSES_BOP = ("origin", "flowering_oak", "cypress", "snowblossom", "rainbow_birch", "yellow_autumn", "orange_autumn", "red_maple", "orange_maple",
               "yellow_maple", "maple", "fir", "redwood", "mahogany", "jacaranda", "palm", "willow", "dead", "magic", "umbran", "hellbark", "empyreal", "pine")


def _eternite(M, c):
    D = M.C.degrade
    c.a("part_table", D("La part de la table"), D("The Table's Share"), ["farmersdelight:honey_glazed_ham_block", "autumnity:pancake", "aquaculture:neptunium_ingot"], (), 3,
        "Un monde ne tient pas que sur des épées. Il faut aussi des repas partagés.", "A world doesn't stand on swords alone. It also takes shared meals.", opt=True)
    c.a("part_bestiaire", D("La part des créatures"), D("The Creatures' Share"), ["alexsmobs:void_worm_eye", "mowziesmobs:sol_visage", "alexscaves:pure_darkness"], (), 3,
        "Trois souvenirs du bestiaire, arrachés à ceux qui ne voulaient pas les donner.",
        "Three keepsakes from the bestiary, taken from those who would not give them.", opt=True)
    c.a("part_forge", D("La part de la forge"), D("The Forge's Share"), ["minecraft:netherite_block", "enlightened_end:adamantite_ingot", ("terramity:iridium", 4)], (), 3,
        "Trois métaux qu'aucun feu ordinaire ne fait fondre.", "Three metals no ordinary fire can melt.", opt=True)
    c.a("deux_astres", D("Les deux astres"), D("The Two Stars"), M.t_check("Nous y sommes", "We are here"), "eternite", 4,
        "Un soleil orange, une lune bleutée, et le même ciel pour les deux.|Cette dernière page est pour ceux qui ont joué ensemble jusqu'au bout.",
        "An orange sun, a bluish moon, and the same sky for both.|This last page is for those who played together to the end.", opt=True)
