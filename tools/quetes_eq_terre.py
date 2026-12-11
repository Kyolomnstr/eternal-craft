"""L'Equinoxe : terre et table (suite) - abeilles, peche, animaux, colonies. Voir quetes_equinoxe.py."""


def abeilles(M):
    c = M.chap("abeilles", "equinoxe_terre", "Abeilles et vergers", "Bees and Orchards", "productivebees:advanced_oak_beehive",
               "Productive Bees, Productive Trees et Buzzier Bees : des ruches qui produisent des minerais et des arbres aux fruits du monde entier.",
               "Productive Bees, Productive Trees and Buzzier Bees: hives that make ores and trees bearing fruit from all over the world.", True)
    c.sec("Les premières ruches", "First Hives")
    c.a("miel", "Du miel", "Honey", ("minecraft:honey_bottle", 4), (), 1,
        "Une ruche, un feu de camp dessous pour calmer les abeilles, et une fiole.|Un feu de camp sous la ruche évite que les abeilles se fâchent.",
        "A hive, a campfire beneath to calm the bees, and a bottle.|A campfire under the hive keeps the bees from getting angry.")
    c.a("rayon", "Des rayons de miel", "Honeycombs", ("minecraft:honeycomb", 8), "miel", 1,
        "Des cisailles sur une ruche pleine.", "Shears on a full hive.")
    c.a("cage", "La cage à abeille", "The Bee Cage", "productivebees:bee_cage", "rayon", 1,
        "Pour attraper une abeille et l'emmener ailleurs.|Clic droit sur une abeille avec la cage vide.",
        "To catch a bee and take it elsewhere.|Right-click a bee with an empty cage.")
    c.a("ruche_avancee", "La ruche avancée", "The Advanced Beehive", "productivebees:advanced_oak_beehive", "rayon", 2,
        "Une ruche qui accepte des améliorations et des boîtes d'extension.", "A hive that accepts upgrades and expansion boxes.")
    c.a("extension", "La boîte d'extension", "The Expansion Box", "productivebees:expansion_box_oak", "ruche_avancee", 1,
        "Plus de place pour plus d'abeilles.", "More room for more bees.")
    c.a("localisateur", "Le localisateur de nids", "The Nest Locator", "productivebees:nest_locator", "cage", 1,
        "Chaque abeille sauvage vit dans un nid bien à elle : pierre, sable, neige, bois de l'End...",
        "Each wild bee lives in its own kind of nest: stone, sand, snow, End wood...")
    c.a("friandise", "Des friandises au miel", "Honey Treats", ("productivebees:honey_treat", 4), "cage", 1,
        "Pour nourrir les abeilles et les faire se reproduire.", "To feed bees and make them breed.")
    c.sec("Transformer les rayons", "Processing Combs")
    c.a("centrifugeuse", "La centrifugeuse", "The Centrifuge", "productivebees:centrifuge", "ruche_avancee", 2,
        "Elle sépare les rayons en cire, en miel et en ce que l'abeille a produit.", "It splits combs into wax, honey and whatever the bee produced.")
    c.a("cire", "La cire", "Wax", ("productivebees:wax", 16), "centrifugeuse", 1,
        "La cire sert à fabriquer bien des choses, dont des bougies.", "Wax is used for many things, candles among them.")
    c.a("centrifugeuse_elec", "La centrifugeuse électrique", "The Powered Centrifuge", "productivebees:powered_centrifuge", "centrifugeuse", 2,
        "Plus rapide, avec un peu d'énergie.", "Faster, with a little power.")
    c.a("embouteilleur", "L'embouteilleur", "The Bottler", "productivebees:bottler", "centrifugeuse", 1,
        "Il met le miel en bouteille tout seul.", "It bottles the honey by itself.")
    c.a("generateur_miel", "Le générateur à miel", "The Honey Generator", "productivebees:honey_generator", "embouteilleur", 1,
        "Du miel qui devient de l'énergie. Les abeilles alimentent la Voie du Soleil.", "Honey turned into power. Bees fuelling the Path of the Sun.", opt=True)
    c.sec("Élevage et gènes", "Breeding and Genes")
    c.a("incubateur", "L'incubateur", "The Incubator", "productivebees:incubator", "friandise", 2,
        "Il fait éclore les larves et grandir les bébés abeilles.", "It hatches larvae and grows baby bees.")
    c.a("chambre_reprod", "La chambre de reproduction", "The Breeding Chamber", "productivebees:breeding_chamber", "incubateur", 2,
        "Croise deux abeilles pour en obtenir une nouvelle espèce.", "Cross two bees to get a new species.")
    c.a("gene", "Les gènes", "Genes", "productivebees:gene_bottle", "incubateur", 1,
        "Productivité, tempérament, endurance : chaque abeille a son caractère, et il se transmet.",
        "Productivity, temper, endurance: every bee has its own character, and it is passed on.")
    c.a("amelio_prod", "L'amélioration de productivité", "The Productivity Upgrade", "productivebees:upgrade_productivity", "ruche_avancee", 1,
        "Des abeilles qui travaillent plus vite.", "Bees that work faster.")
    c.a("amelio_prod4", "Productivité au maximum", "Maximum Productivity", "productivebees:upgrade_productivity_4", "amelio_prod", 2,
        "Le meilleur rendement possible pour une ruche.", "The best output a hive can give.")
    c.a("ruche_reine", "Une ruche royale", "A Royal Apiary", M.t_check("Mes ruches tournent toutes seules", "My hives run on their own"),
        ["chambre_reprod", "centrifugeuse_elec", "amelio_prod4"], 3,
        "Des milliers d'ailes qui bourdonnent pour toi, du lever au coucher du soleil.", "Thousands of wings buzzing for you from sunrise to sunset.")
    c.sec("Les vergers", "Orchards")
    c.a("pollen", "Le pollen", "Pollen", "productivetrees:pollen", (), 1,
        "Productive Trees : les arbres se croisent comme les abeilles, grâce au pollen.|Récolte le pollen des feuilles en fleur avec le tamis à pollen.",
        "Productive Trees: trees cross-breed like bees, thanks to pollen.|Collect pollen from flowering leaves with the pollen sifter.")
    c.a("tamis", "Le tamis à pollen", "The Pollen Sifter", "productivetrees:pollen_sifter", "pollen", 1,
        "Il trie le pollen des feuilles.", "It sifts pollen out of leaves.")
    c.a("pomme", "Des pommes de toutes sortes", "Apples of Every Kind", ["productivetrees:granny_smith_apple", "productivetrees:golden_delicious_apple"], "pollen", 1,
        "Granny Smith, Golden : le pommier a bien des cousins.", "Granny Smith, Golden: the apple tree has many cousins.")
    c.a("agrumes", "Des agrumes", "Citrus Fruits", ["productivetrees:orange", "productivetrees:lemon", "productivetrees:lime"], "pollen", 1,
        "Le soleil en fruit.", "Sunshine in fruit form.")
    c.a("noix", "Des noix", "Nuts", ["productivetrees:hazelnut", "productivetrees:almond", "productivetrees:pecan"], "pollen", 1,
        "À griller sur le feu de camp, les soirs d'automne.", "To roast over the campfire on autumn evenings.")
    c.a("exotiques", "Des fruits exotiques", "Exotic Fruits", ["productivetrees:mango", "productivetrees:banana", "productivetrees:coconut"], "agrumes", 1,
        "Ils viennent de loin. Très loin.", "They come from far away. Very far away.")
    c.a("cafe", "Le café", "Coffee", "productivetrees:roasted_coffee_bean", "exotiques", 1,
        "Pour les nuits blanches passées à automatiser.", "For sleepless nights spent automating.")
    c.a("scierie", "La scierie", "The Sawmill", "productivetrees:sawmill", "pollen", 1,
        "Plus de planches par bûche, et de la sciure en bonus.", "More planks per log, and sawdust as a bonus.")
    c.a("sirop", "Le sirop d'érable", "Maple Syrup", "productivetrees:maple_syrup", "scierie", 1,
        "Sur des crêpes, avec des amis, un matin d'hiver.", "On pancakes, with friends, on a winter morning.")
    c.a("verger", "Un verger du monde", "An Orchard of the World", M.t_check("Mon verger est planté", "My orchard is planted"),
        ["noix", "cafe", "sirop", "pomme"], 3,
        "Des arbres de tous les continents, côte à côte, sous le même soleil.", "Trees from every continent, side by side, under the same sun.")
    c.sec("Buzzier Bees", "Buzzier Bees")
    c.a("lampe_miel", "Une lampe à miel", "A Honey Lamp", "buzzier_bees:honey_lamp", "miel", 1,
        "Une lumière douce et dorée.", "A soft golden light.")
    c.a("trefle", "Un trèfle à quatre feuilles", "A Four-Leaf Clover", "buzzier_bees:four_leaf_clover", "miel", 1,
        "Il paraît que ça porte bonheur. On n'est jamais trop prudent.", "They say it brings luck. Can't be too careful.", opt=True)
    c.a("pomme_miel", "Une pomme au miel", "A Honey Apple", "buzzier_bees:honey_apple", "miel", 1,
        "Un dessert simple, sucré, parfait.", "A simple, sweet, perfect dessert.")
    return c


def peche(M):
    c = M.chap("peche", "equinoxe_terre", "Pêche et océans", "Fishing and Oceans", "aquaculture:iron_fishing_rod",
               "Aquaculture 2, Upgrade Aquatic et les créatures de la mer : cannes, hameçons, poissons rares et trésors engloutis.",
               "Aquaculture 2, Upgrade Aquatic and sea creatures: rods, hooks, rare fish and sunken treasure.", True)
    c.sec("Les cannes à pêche", "Fishing Rods")
    c.a("canne", "Une canne à pêche", "A Fishing Rod", "minecraft:fishing_rod", (), 1,
        "Un bâton, une ficelle, et beaucoup de patience.", "A stick, a string, and a lot of patience.")
    c.a("ver", "Des vers de terre", "Worms", ("aquaculture:worm", 8), "canne", 1,
        "Un appât qui fait mordre plus vite.|On les trouve en creusant la terre, ou dans une ferme à vers.",
        "Bait that gets bites faster.|Dig them out of dirt, or raise them in a worm farm.")
    c.a("ferme_vers", "La ferme à vers", "The Worm Farm", "aquaculture:worm_farm", "ver", 1,
        "Mets-y des restes de nourriture, récupère des vers.", "Put food scraps in, get worms out.")
    c.a("canne_fer", "La canne en fer", "The Iron Fishing Rod", "aquaculture:iron_fishing_rod", "canne", 1,
        "Plus solide, et elle accepte hameçons, fils et bouchons.", "Sturdier, and it takes hooks, lines and bobbers.")
    c.a("boite", "La boîte à pêche", "The Tackle Box", "aquaculture:tackle_box", "canne_fer", 1,
        "Pour ranger et changer hameçons et appâts.", "To store and swap hooks and bait.")
    c.a("hamecon", "Des hameçons spéciaux", "Special Hooks", ["aquaculture:double_hook", "aquaculture:heavy_hook"], "boite", 1,
        "Deux poissons d'un coup, ou les plus lourds qui ne s'échappent pas.", "Two fish at once, or the heaviest ones that never get away.")
    c.a("hamecon_lumineux", "L'hameçon de redstone", "The Redstone Hook", "aquaculture:redstone_hook", "hamecon", 1,
        "La nuit, les poissons rares sont curieux.", "At night, rare fish are curious.", opt=True)
    c.a("canne_or", "La canne en or", "The Gold Fishing Rod", "aquaculture:gold_fishing_rod", "canne_fer", 1,
        "Plus de chances de trésors.", "Better odds of treasure.")
    c.a("canne_diamant", "La canne en diamant", "The Diamond Fishing Rod", "aquaculture:diamond_fishing_rod", "canne_or", 2,
        "Une canne digne des plus grandes prises.", "A rod worthy of the biggest catches.")
    c.sec("Les poissons", "The Fish")
    c.a("couteau_filet", "Le couteau à filet", "The Fillet Knife", "aquaculture:iron_fillet_knife", "canne", 1,
        "Un gros poisson donne plusieurs filets.", "A big fish gives several fillets.")
    c.a("filet", "Des filets de poisson", "Fish Fillets", ("aquaculture:fish_fillet_cooked", 8), "couteau_filet", 1,
        "Grillés, simples, délicieux.", "Grilled, simple, delicious.")
    c.a("truite", "Une truite arc-en-ciel", "A Rainbow Trout", "aquaculture:rainbow_trout", "canne", 1,
        "Elle aime les rivières fraîches.", "It loves cool rivers.")
    c.a("thon", "Un thon", "A Tuna", "aquaculture:tuna", "canne_fer", 1,
        "Un poisson du grand large.", "A fish of the open sea.")
    c.a("piranha", "Un piranha", "A Piranha", "aquaculture:piranha", "canne_fer", 1,
        "Dans les rivières de la jungle. Garde tes doigts.", "In jungle rivers. Mind your fingers.")
    c.a("arapaima", "L'arapaima", "The Arapaima", "aquaculture:arapaima", "canne_or", 2,
        "Un géant des fleuves de la jungle, aussi long qu'un homme.", "A giant of jungle rivers, as long as a person.")
    c.a("sushi", "Des sushis", "Sushi", "aquaculture:sushi", "filet", 1,
        "Du riz, du poisson, un peu d'algue.", "Rice, fish, a bit of seaweed.")
    c.a("trophee", "Un trophée de pêche", "A Fishing Trophy", "aquaculture:oak_fish_mount", "arapaima", 1,
        "Accroche ta plus belle prise au mur. Et raconte l'histoire à qui veut l'entendre.",
        "Hang your best catch on the wall. And tell the story to anyone who'll listen.")
    c.sec("Les trésors engloutis", "Sunken Treasure")
    c.a("bouteille", "Un message dans une bouteille", "A Message in a Bottle", "aquaculture:message_in_a_bottle", "canne_fer", 1,
        "Quelqu'un, quelque part, a écrit ces mots il y a longtemps.", "Someone, somewhere, wrote these words long ago.", opt=True)
    c.a("coffre_tresor", "Un coffre au trésor", "A Treasure Chest", "aquaculture:treasure_chest", "canne_or", 2,
        "Repêché au fond de l'eau. Qu'y a-t-il dedans ?", "Fished up from the depths. What's inside?")
    c.a("neptunium", "Le neptunium", "Neptunium", ("aquaculture:neptunium_ingot", 4), "coffre_tresor", 2,
        "Le métal des profondeurs, remonté dans les trésors de Neptune.", "The metal of the deep, hauled up in Neptune's treasures.")
    c.a("equip_neptune", "L'équipement de Neptune", "Neptune's Gear", ["aquaculture:neptunium_chestplate", "aquaculture:neptunium_fishing_rod"], "neptunium", 3,
        "Respirer, nager et pêcher comme un dieu de la mer.", "Breathe, swim and fish like a sea god.")
    c.sec("Les créatures de la mer", "Sea Creatures")
    c.a("brochet", "Un brochet", "A Pike", "upgrade_aquatic:pike", "canne", 1,
        "Upgrade Aquatic peuple les rivières de nouveaux poissons.", "Upgrade Aquatic fills the rivers with new fish.")
    c.a("meduse", "Une méduse en seau", "A Jellyfish in a Bucket", "upgrade_aquatic:jellyfish_bucket", (), 1,
        "Belle, lumineuse, et un peu piquante.", "Beautiful, glowing, and a little stinging.", opt=True)
    c.a("dent", "La dent de thrasher", "A Thrasher Tooth", "upgrade_aquatic:thrasher_tooth", (), 2,
        "Les thrashers rôdent dans les océans gelés. Ils frappent avec des ondes de choc.",
        "Thrashers lurk in frozen oceans. They strike with shockwaves.")
    c.a("prismarine", "La prismarine lumineuse", "Luminous Prismarine", "upgrade_aquatic:luminous_prismarine", "dent", 1,
        "Une lumière sous-marine pour une base engloutie.", "Underwater light for a sunken base.")
    c.a("koi", "Une carpe koï", "A Koi Fish", "crittersandcompanions:koi_fish", "canne", 1,
        "Dans les bassins calmes. Elle porte chance, dit-on.", "In calm ponds. It brings luck, they say.")
    c.a("perle", "Une perle", "A Pearl", "crittersandcompanions:pearl", (), 1,
        "Ouvre les palourdes au fond de la mer.", "Open the clams at the bottom of the sea.", opt=True)
    c.a("grand_pecheur", "Le grand pêcheur", "The Master Angler", M.t_check("La mer n'a plus de secrets", "The sea holds no more secrets"),
        ["equip_neptune", "trophee", "sushi", "prismarine"], 4,
        "Le soleil se couche sur la mer, la lune se lève sur le lac. Et ça mord toujours.",
        "The sun sets over the sea, the moon rises over the lake. And they're still biting.")
    return c


def elevage(M):
    c = M.chap("elevage", "equinoxe_terre", "Animaux et compagnons", "Animals and Companions", "minecraft:lead",
               "Élever, apprivoiser, se faire des amis à poils, à plumes ou à écailles.",
               "Breed, tame and befriend furry, feathered or scaly companions.", True)
    c.sec("La basse-cour", "The Farmyard")
    c.a("laisse", "Une laisse", "A Lead", "minecraft:lead", (), 1,
        "Pour ramener les animaux à la maison.", "To bring animals home.")
    c.a("enclos", "Un enclos", "A Pen", ("minecraft:oak_fence", 16), "laisse", 1,
        "Animal Pens : un enclos bien fait garde les animaux et facilite la récolte.", "Animal Pens: a good pen keeps animals in and makes harvesting easy.")
    c.a("nid", "Le nid de paille", "The Hay Nest", "incubation:hay_nest", "enclos", 1,
        "Incubation : les poules pondent dans les nids, et les œufs éclosent pour de vrai.", "Incubation: hens lay in nests, and eggs really hatch.")
    c.a("caisse_oeufs", "La caisse à œufs", "The Egg Crate", "incubation:chicken_egg_crate", "nid", 1,
        "Pour ranger toute la ponte de la semaine.", "To store a whole week of eggs.")
    c.a("oeufs_brouilles", "Des œufs brouillés", "Scrambled Eggs", "incubation:scrambled_eggs", "nid", 1,
        "Le petit-déjeuner des héros.", "The breakfast of heroes.")
    c.a("cuir", "Un élevage de vaches", "A Cattle Farm", ("minecraft:leather", 16), "enclos", 1,
        "Du cuir pour les livres, les sacs et les selles.", "Leather for books, bags and saddles.")
    c.a("laine", "De la laine", "Wool", M.t_tag("minecraft:wool", 16, "minecraft:white_wool", "16 laines", "16 wool"), "enclos", 1,
        "Pour les lits, les tapis et les bannières.", "For beds, carpets and banners.")
    c.sec("Montures", "Mounts")
    c.a("selle", "Une selle", "A Saddle", "minecraft:saddle", (), 1,
        "Un cheval rapide change tout quand le monde est grand.", "A fast horse changes everything when the world is big.")
    c.a("armure_cheval", "Une armure pour cheval", "Horse Armor", "minecraft:iron_horse_armor", "selle", 1,
        "Ton fidèle destrier mérite d'être protégé.", "Your faithful steed deserves protection.")
    c.a("jade_cheval", "L'armure de jade", "Jade Horse Armor", "sullysmod:jade_horse_armor", "armure_cheval", 2,
        "Sully's Mod : une armure de jade, aussi belle que solide.", "Sully's Mod: jade armor, as beautiful as it is sturdy.", opt=True)
    c.sec("Compagnons", "Companions")
    c.a("loup", "Un loup apprivoisé", "A Tamed Wolf", ("minecraft:bone", 8), (), 1,
        "Quelques os, de la patience, et un ami pour la vie.", "A few bones, some patience, and a friend for life.")
    c.a("chat", "Un chat", "A Cat", ("minecraft:cod", 4), (), 1,
        "Il éloigne les creepers. Et il dort sur ton lit.", "It keeps creepers away. And sleeps on your bed.")
    c.a("libellule", "L'armure de libellule", "Dragonfly Armor", "crittersandcompanions:iron_dragonfly_armor", "loup", 1,
        "Critters and Companions : apprivoise une libellule et protège-la.", "Critters and Companions: tame a dragonfly and protect it.", opt=True)
    c.a("soie", "La soie des vers", "Silkworm Silk", "crittersandcompanions:silk", (), 1,
        "Les vers à soie tissent des cocons dans les forêts.", "Silkworms spin cocoons in the forests.")
    c.a("grappin", "Le grappin", "The Grappling Hook", "crittersandcompanions:grappling_hook", "soie", 2,
        "Accroche-toi aux falaises comme un aventurier de cinéma.", "Swing from cliffs like a movie adventurer.")
    c.a("gland_chapeau", "Un chapeau de gland", "An Acorn Hat", "crittersandcompanions:acorn_hat", "soie", 1,
        "Pour ton furet. Parce qu'il le vaut bien.", "For your ferret. Because it deserves it.", opt=True)
    c.a("crabe", "Une pince de crabe", "A Crab Claw", "ecologics:crab_claw", (), 1,
        "Ecologics : les crabes des plages. Une pince augmente ta portée.", "Ecologics: beach crabs. A claw extends your reach.")
    c.a("noix_coco", "Une noix de coco", "A Coconut", "ecologics:coconut", (), 1,
        "Elle tombe des palmiers. Attention à la tête.", "It falls from palm trees. Watch your head.")
    c.a("champignon", "Le champignon des Ribbits", "The Ribbits' Toadstool", "ribbits:toadstool", (), 1,
        "Les Ribbits, petites grenouilles des marais, vivent dans des villages de champignons.", "Ribbits, little swamp frogs, live in toadstool villages.", opt=True)
    c.a("maraca", "La maraca", "The Maraca", "ribbits:maraca", "champignon", 1,
        "Joue de la musique avec les Ribbits !", "Play music with the Ribbits!", opt=True)
    c.a("ami_animaux", "L'ami des bêtes", "Friend of All Creatures", M.t_check("Ma ménagerie est complète", "My menagerie is complete"),
        ["caisse_oeufs", "laine", "armure_cheval", "loup", "chat", "grappin"], 3,
        "Le matin, tout le monde réclame son repas. Le soir, tout le monde dort au chaud.",
        "In the morning everyone wants breakfast. At night everyone sleeps warm.")
    return c


def colonies(M):
    c = M.chap("colonies", "equinoxe_terre", "Colonies", "Colonies", "minecolonies:supplycampdeployer",
               "MineColonies : fonde un village de colons et regarde-le grandir.", "MineColonies: found a village of colonists and watch it grow.", True)
    c.sec("Fonder la colonie", "Founding the Colony")
    c.a("camp", "Le camp de ravitaillement", "The Supply Camp", "minecolonies:supplycampdeployer", (), 1,
        "Toute colonie commence par une tente et un peu de courage.|Pose-le, il construit un petit camp avec un coffre de départ.",
        "Every colony starts with a tent and a little courage.|Place it and it builds a small camp with a starter chest.")
    c.a("mairie", "L'hôtel de ville", "The Town Hall", "minecolonies:blockhuttownhall", "camp", 2,
        "Le cœur de ta colonie. Choisis bien l'endroit : tout se construira autour.", "The heart of your colony. Choose the spot well: everything will be built around it.")
    c.a("sceptre", "L'outil de construction", "The Build Tool", "structurize:sceptergold", "mairie", 1,
        "Il montre où chaque bâtiment va se poser, avant même la première pierre.", "It shows where each building will go, before the first stone is laid.")
    c.a("batisseur", "Le bâtisseur", "The Builder", "minecolonies:blockhutbuilder", "mairie", 1,
        "Il construit tout le reste. Donne-lui des matériaux, il fera des merveilles.", "They build everything else. Give them materials and they'll work wonders.")
    c.a("maison", "Une maison pour les colons", "A House for Colonists", "minecolonies:blockhutcitizen", "batisseur", 1,
        "Plus de maisons, plus de colons.", "More houses, more colonists.")
    c.a("presse_papier", "Le presse-papiers", "The Clipboard", "minecolonies:clipboard", "batisseur", 1,
        "Toutes les demandes des colons au même endroit.", "Every colonist request in one place.")
    c.a("banniere", "La bannière de la colonie", "The Colony Banner", "minecolonies:colony_banner", "mairie", 1,
        "Pour que tout le monde sache qui vit ici.", "So everyone knows who lives here.", opt=True)
    c.sec("Nourrir et produire", "Feeding and Producing")
    c.a("cuisine", "Le restaurant", "The Restaurant", "minecolonies:blockhutcook", "batisseur", 1,
        "Des colons qui mangent bien travaillent bien.", "Colonists who eat well work well.")
    c.a("bucheron", "Bûcheron et mineur", "Forester and Miner", ["minecolonies:blockhutlumberjack", "minecolonies:blockhutminer"], "batisseur", 1,
        "Le bois et la pierre ne viendront pas tout seuls.", "Wood and stone won't come by themselves.")
    c.a("fermier", "Fermier et pêcheur", "Farmer and Fisher", ["minecolonies:blockhutfarmer", "minecolonies:blockhutfisherman"], "cuisine", 1,
        "De quoi remplir les assiettes du restaurant.", "Enough to fill the restaurant's plates.")
    c.a("boulangerie", "La boulangerie", "The Bakery", "minecolonies:blockhutbaker", "fermier", 1,
        "L'odeur du pain chaud dans toute la colonie.", "The smell of fresh bread all through the colony.")
    c.a("eleveurs", "Les éleveurs", "The Herders", ["minecolonies:blockhutcowboy", "minecolonies:blockhutshepherd", "minecolonies:blockhutchickenherder"], "fermier", 1,
        "Vaches, moutons, poules : chacun a son éleveur.", "Cows, sheep, chickens: each has its herder.")
    c.a("scierie", "La scierie", "The Sawmill", "minecolonies:blockhutsawmill", "bucheron", 1,
        "Le menuisier fabrique les objets en bois.", "The carpenter crafts wooden items.")
    c.a("tailleur", "Le tailleur de pierre", "The Stonemason", "minecolonies:blockhutstonemason", "bucheron", 1,
        "Toutes les pierres travaillées de la colonie.", "All the colony's dressed stone.")
    c.a("forgeron", "Le forgeron", "The Blacksmith", "minecolonies:blockhutblacksmith", "tailleur", 1,
        "Outils et armures pour tous les colons.", "Tools and armor for every colonist.")
    c.a("fonderie", "La fonderie", "The Smeltery", "minecolonies:blockhutsmeltery", "forgeron", 1,
        "Le fondeur transforme les minerais du mineur en lingots.", "The smelter turns the miner's ores into ingots.")
    c.a("composteur", "Le composteur", "The Composter", "minecolonies:blockhutcomposter", "fermier", 1,
        "Les déchets deviennent de l'engrais pour les champs.", "Waste becomes fertiliser for the fields.")
    c.a("apiculteur", "L'apiculteur", "The Beekeeper", "minecolonies:blockhutbeekeeper", "eleveurs", 1,
        "Du miel et de la cire pour la colonie.", "Honey and wax for the colony.", opt=True)
    c.sec("Organiser", "Organising")
    c.a("entrepot", "Entrepôt et coursier", "Warehouse and Courier", ["minecolonies:blockhutwarehouse", "minecolonies:blockhutdeliveryman"], "bucheron", 2,
        "Les objets circulent tout seuls entre les bâtiments.", "Items travel between buildings on their own.")
    c.a("taverne", "La taverne", "The Tavern", "minecolonies:blockhuttavern", "maison", 1,
        "Les visiteurs s'y arrêtent. Certains voudront rester.", "Visitors stop by. Some will want to stay.")
    c.a("ecole", "L'école", "The School", "minecolonies:blockhutschool", "maison", 1,
        "Les enfants de la colonie y apprennent avant de travailler.", "The colony's children learn there before they work.")
    c.a("bibliotheque", "La bibliothèque", "The Library", "minecolonies:blockhutlibrary", "ecole", 1,
        "Les colons y améliorent leurs compétences.", "Colonists improve their skills there.")
    c.a("hopital", "L'hôpital", "The Hospital", "minecolonies:blockhuthospital", "maison", 1,
        "Les colons malades ou blessés y guérissent.", "Sick or injured colonists heal there.")
    c.a("universite", "L'université", "The University", "minecolonies:blockhutuniversity", ["entrepot", "fermier"], 3,
        "Le savoir rend la colonie plus forte, recherche après recherche.", "Knowledge makes the colony stronger, one research at a time.")
    c.a("mecanicien", "Le mécanicien", "The Mechanic", "minecolonies:blockhutmechanic", "universite", 1,
        "Pour les objets techniques : rails, pistons, redstone.", "For technical items: rails, pistons, redstone.")
    c.a("alchimiste", "L'alchimiste", "The Alchemist", "minecolonies:blockhutalchemist", "universite", 1,
        "Potions et remèdes pour toute la colonie.", "Potions and remedies for the whole colony.", opt=True)
    c.a("enchanteur", "L'enchanteur", "The Enchanter", "minecolonies:blockhutenchanter", "universite", 2,
        "Il fabrique des livres enchantés et de l'expérience pour la colonie.", "They make enchanted books and experience for the colony.")
    c.sec("Défendre", "Defending")
    c.a("garde", "La tour de garde", "The Guard Tower", "minecolonies:blockhutguardtower", "maison", 1,
        "Les nuits sont longues, et les zombies curieux.", "The nights are long, and zombies are curious.")
    c.a("torche", "La Méga Torche", "The Mega Torch", "torchmaster:megatorch", "garde", 1,
        "Elle empêche les monstres d'apparaître dans un grand rayon. Les gnomes de Terramity aussi.",
        "It stops monsters from spawning in a wide radius. Terramity's gnomes too.")
    c.a("caserne", "La caserne", "The Barracks", "minecolonies:blockhutbarracks", "garde", 2,
        "Quand les barbares attaquent, la colonie est prête.", "When barbarians attack, the colony is ready.")
    c.a("archers", "Le camp d'archers", "The Archery", "minecolonies:blockhutarchery", "garde", 1,
        "Les gardes s'entraînent au tir.", "Guards train their aim.")
    c.a("academie", "L'académie de combat", "The Combat Academy", "minecolonies:blockhutcombatacademy", "garde", 1,
        "Les chevaliers s'y entraînent à l'épée.", "Knights train with the sword.")
    c.a("ville", "Une vraie ville", "A Real Town", M.t_check("Ma colonie est une ville", "My colony is a town"),
        ["universite", "caserne", "fonderie", "taverne", "enchanteur"], 4,
        "Des dizaines de colons, des rues animées, des lanternes au crépuscule : tu as bâti une ville.",
        "Dozens of colonists, lively streets, lanterns at dusk: you have built a town.")
    return c
