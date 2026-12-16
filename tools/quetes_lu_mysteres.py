"""Voie de la Lune : les mysteres (Terramity, enchantements et Apotheosis, Sons of Sins et Gardens of the Dead).
Chapitres nouveaux de la 0.7.0. Voir quetes.py pour l'API."""


def terramity(M):
    c = M.chap("terramity", "lune_mysteres", "Terramity", "Terramity", "terramity:ruby",
               "Gemmes, bijoux, armes à feu, gnomes, fées et monstres légendaires : un monde de trésors cachés.",
               "Gems, trinkets, firearms, gnomes, fairies and legendary monsters: a world of hidden treasures.")
    c.sec("Les gemmes", "Gems")
    c.a("rubis", "Le rubis", "Ruby", ("terramity:ruby", 4), (), 1,
        "Une pierre rouge comme une braise.|Terramity ajoute de nouveaux minerais : le rubis dans le Nether, le saphir dans les biomes enneigés, la topaze dans les biomes arides, l'onyx dans l'End.",
        "A stone red as an ember.|Terramity adds new ores: ruby in the Nether, sapphire in snowy biomes, topaz in arid biomes, onyx in the End.")
    c.a("saphir", "Le saphir", "Sapphire", ("terramity:sapphire", 4), (), 1,
        "Bleu comme une nuit claire.", "Blue as a clear night.")
    c.a("topaze", "La topaze", "Topaz", ("terramity:topaz", 4), (), 1,
        "Dorée comme un soleil d'automne.", "Golden as an autumn sun.")
    c.a("outils_gemmes", "Des outils en gemmes", "Gem Tools", ["terramity:ruby_sword", "terramity:sapphire_pickaxe"], ["rubis", "saphir"], 1,
        "Plus beaux que le fer, et bien plus solides.", "Prettier than iron, and much stronger.")
    c.a("armure_topaze", "L'armure en topaze", "Topaz Armour",
        ["terramity:topaz_armor_helmet", "terramity:topaz_armor_chestplate", "terramity:topaz_armor_leggings", "terramity:topaz_armor_boots"], "topaze", 1,
        "Une armure qui brille au soleil.", "Armour that shines in the sun.", opt=True)
    c.a("iridium", "L'iridium", "Iridium", ("terramity:iridium", 4), "dimlite", 1,
        "Un métal rare des profondeurs, du Nether et de l'End.|Son minerai ne se mine qu'avec une pioche en dimlite, en cosmilite ou en virentium.",
        "A rare metal from the depths, the Nether and the End.|Its ore can only be mined with a dimlite, cosmilite or virentium pickaxe.")
    c.a("onyx", "L'onyx", "Onyx", ("terramity:onyx", 4), "outils_gemmes", 2,
        "Une pierre noire de l'End, dure comme la nuit.", "A black stone from the End, hard as the night.")
    c.a("dimlite", "La dimlite", "Dimlite", ("terramity:dimlite_ingot", 4), "outils_gemmes", 2,
        "Un métal qui semble absorber la lumière.|La dimlite brute (untapped dimlite) se trouve tout au fond, et se mine avec une pioche en netherite. Regarde ensuite sa recette dans JEI.",
        "A metal that seems to swallow light.|Untapped dimlite lies at the very bottom of the world and needs a netherite pickaxe. Then check its recipe in JEI.")
    c.sec("Les bijoux", "Trinkets")
    c.a("anneau", "Un anneau de diamant", "A Diamond Ring", "terramity:diamond_ring", "outils_gemmes", 1,
        "Terramity a des dizaines de bijoux, chacun avec un pouvoir.|Ils se portent dans les emplacements de bijoux (Curios).",
        "Terramity has dozens of trinkets, each with a power.|They are worn in the trinket slots (Curios).")
    c.a("nuage", "Le nuage en bouteille", "The Cloud in a Bottle", "terramity:cloud_in_a_bottle", "anneau", 1,
        "Un double saut, tout simplement.", "A double jump, simply.")
    c.a("ceinture", "La ceinture anti-gravité", "The Anti-Gravity Belt", "terramity:anti_gravity_belt", "nuage", 1,
        "Tu tombes moins vite. Beaucoup moins vite.", "You fall slower. Much slower.")
    c.a("puissance", "L'anneau de puissance", "The Band of Power", "terramity:band_of_power", "anneau", 1,
        "Un peu plus de force à chaque coup.", "A little more strength in every blow.")
    c.a("agilite", "L'anneau d'agilité", "The Agility Ring", "terramity:agility_ring", "anneau", 1,
        "Plus rapide, plus léger.", "Faster, lighter.", opt=True)
    c.a("charme", "Le charme de lévitation", "The Hover Charm", "terramity:hover_charm", "ceinture", 1,
        "Flotter quelques instants au-dessus du vide.", "Float a few moments above the void.", opt=True)
    c.a("de", "Le dé de la chance", "The Lucky Dice", "terramity:lucky_dice", "anneau", 1,
        "La chance sourit à ceux qui la provoquent.", "Luck smiles on those who tempt it.", opt=True)
    c.sec("Les armes à feu", "Firearms")
    c.a("armurier", "La station de l'armurier", "The Gunsmith Station", "terramity:gunsmith_station", "iridium", 1,
        "Terramity a ses propres armes à feu, fabriquées ici.", "Terramity has its own firearms, made here.")
    c.a("pistolet", "Le premier pistolet", "The First Pistol", ["terramity:basic_pistol", ("terramity:copper_round", 16)], "armurier", 1,
        "Simple, fiable, bruyant.", "Simple, reliable, loud.")
    c.a("fusil", "Le fusil", "The Rifle", "terramity:basic_rifle", "pistolet", 1,
        "Pour viser plus loin.", "To aim further.")
    c.a("sac_munitions", "Le sac de munitions", "The Ammo Bag", "terramity:ammo_bag", "pistolet", 1,
        "Toutes tes balles au même endroit.", "All your rounds in one place.", opt=True)
    c.a("six_coups", "Le six-coups", "The Six Shooter", "terramity:six_shooter", "fusil", 1,
        "Le revolver des grandes plaines.", "The revolver of the great plains.", opt=True)
    c.a("lance_roquette", "Le lance-roquettes", "The Rocket Launcher", "terramity:rocket_launcher", "fusil", 2,
        "Pour les problèmes vraiment gros.", "For really big problems.")
    c.sec("Gnomes, fées et monstres", "Gnomes, Fairies and Monsters")
    c.a("gnome", "Les gnomes des cavernes", "Cave Gnomes", M.kill("terramity:cave_gnome"), (), 1,
        "De petits voleurs qui vivent sous terre.|Les gnomes et les fées n'apparaissent pas dans la zone d'une Mega Torch (Torchmaster) : il faut sortir de tes bases pour les trouver.",
        "Little thieves who live underground.|Gnomes and fairies don't spawn within a Mega Torch's range (Torchmaster): you have to leave your bases to find them.")
    c.a("fees", "La poussière de fée", "Fairy Dust", ("terramity:fairy_dust", 4), (), 1,
        "Les fées volent la nuit, loin des lumières. Leur poussière est magique.|Elles aussi fuient la Mega Torch.",
        "Fairies fly at night, far from the lights. Their dust is magical.|They too avoid the Mega Torch.")
    c.a("roi_gnome", "La garde royale", "The Royal Guard", M.kill("terramity:royal_gnome", 1, "terramity:blue_gnome_hat_helmet"), "gob", 2,
        "Les gnomes royaux ne quittent jamais leur roi.|On les croise quand Gob se bat : il les appelle à l'aide.",
        "Royal gnomes never leave their king.|You meet them when Gob fights: he calls them for help.", opt=True)
    c.a("statue", "La statue de gnome dorée", "The Golden Gnome Statue", "terramity:golden_gnome_statue", "gnome", 1,
        "Elle dort au milieu de la Cour des gnomes, dans les forêts sombres et les marais.|C'est elle qui réveille Gob : clic droit avec un chapeau de gnome rouge.", "It sleeps in the middle of the Court of Gnomes, in dark forests and swamps.|It is what awakens Gob: right-click it with a red gnome hat.", opt=True)
    c.a("super_renifleur", "Le super renifleur", "The Super Sniffer", M.kill("terramity:super_sniffer", 1, "terramity:super_sniffers_pelt"), "i_foudre", 3,
        "Un renifleur géant et furieux, plus dur encore que Gundalf. Sa fourrure est un trésor.|Défi facultatif, après Gundalf : fais tomber la foudre juste à côté d'un renifleur. C'est le seul à laisser le patron de forge en cosmilite.",
        "A giant, furious sniffer, even tougher than Gundalf. Its pelt is a treasure.|Optional challenge, after Gundalf: strike lightning right next to a sniffer. It is the only one that drops the cosmilite smithing template.", opt=True)
    c.a("gob", "Gob", "Gob", M.kill("terramity:gob", 1, "terramity:gobs_claymore"), ["gnome", "i_gob"], 3,
        "Le roi des gnomes, et le premier grand boss de Terramity.|Clic droit sur la statue dorée de la Cour des gnomes avec un chapeau de gnome rouge.", "The King of Gnomes, and Terramity's first great boss.|Right-click the golden statue in the Court of Gnomes with a red gnome hat.")
    c.a("gundalf", "Gundalf", "Gundalf", M.kill("terramity:gundalf", 1, "terramity:gundalfs_hat_helmet"), "i_merlin", 4,
        "Le maître des sorciers de l'ombre, et le dernier boss de Terramity.|Il arrive à la fin du combat contre Merlin et Circé, dans une Cathédrale chthonienne, sur le toit du Nether. Il laisse l'antiprisme.",
        "Master of the Shadow Wizards, and Terramity's last boss.|He arrives at the end of the fight against Merlin and Circe, in a Chthonic Cathedral on the Nether roof. He drops the antiprism.")
    c.a("duskrok", "Duskrok", "Duskrok", M.kill("terramity:duskrok", 1, "terramity:duskrok_greatsword"), (), 2,
        "Un géant de pierre du crépuscule. Il ne se bat pas, il écrase.|Il rôde dans les déserts, les badlands et les vallées de sable des âmes.",
        "A dusk stone giant. It doesn't fight, it crushes.|It roams deserts, badlands and soul sand valleys.")
    c.a("hellrok", "Hellrok", "Hellrok", M.kill("terramity:hellrok", 1, "terramity:hellrok_gigaton_hammer"), "duskrok", 2,
        "Le frère infernal de Duskrok, né dans le Nether.|On le croise dans les étendues du Nether et les forêts carmin.",
        "Duskrok's infernal brother, born in the Nether.|It wanders the Nether wastes and crimson forests.")
    c.a("ultra_renifleur", "L'ultra renifleur", "The Ultra Sniffer", M.kill("terramity:ultra_sniffer", 1, "terramity:ultra_sniffers_pelt"), "super_renifleur", 3,
        "Le défi le plus dur de Terramity, facultatif.|Refais tomber la foudre sur le super renifleur en phase 2, quand il a moins de 10 % de sa vie.", "Terramity's hardest challenge, optional.|Strike the super sniffer with lightning again in phase 2, below 10% health.", opt=True)
    c.a("gardien", "Le gardien des épreuves", "The Trial Guardian", M.kill("terramity:trial_guardian"), "i_sentinelle", 3,
        "Le deuxième grand boss, après Gob.|Dans une Flèche des épreuves, en plein océan : insère une clé de la flèche dans la serrure. Son bâton ouvre la matière noire.",
        "The second great boss, after Gob.|In a Trial Spire, out in the ocean: put a spire key in the lock. Its staff opens up black matter.")
    c.sec("Les métaux légendaires", "Legendary Metals")
    c.a("cosmilite", "La cosmilite", "Cosmilite", ("terramity:cosmilite_ingot", 4), "onyx", 2,
        "Un métal tombé du ciel, qui scintille comme les étoiles.", "A metal fallen from the sky, twinkling like the stars.")
    c.a("hellspec", "L'alliage hellspec", "Hellspec Alloy", ("terramity:hellspec_alloy", 4), "i_matiere", 2,
        "Forgé dans la chaleur du Nether.", "Forged in the heat of the Nether.")
    c.a("nyxium", "Le nyxium", "Nyxium", ("terramity:nyxium", 4), ["i_antiprisme", "hellspec"], 2,
        "Le métal de la nuit, pour les chevaliers de la Lune.|Il demande un antiprisme et du profanum (miné avec une pioche en hellspec).",
        "The metal of night, for knights of the Moon.|It needs an antiprism and profanum (mined with a hellspec pickaxe).")
    c.a("armure_nyxium", "L'armure du chevalier de Nyx", "The Nyxium Knight Armour",
        ["terramity:nyxium_knight_helmet", "terramity:nyxium_knight_chestplate", "terramity:nyxium_knight_leggings", "terramity:nyxium_knight_boots"], "nyxium", 3,
        "Une armure noire comme la nuit sans lune.", "Armour black as a moonless night.")
    c.a("reverium", "Le reverium", "Reverium", ("terramity:reverium", 4), ["i_antiprisme", "hellspec"], 2,
        "Un métal sacré, pour les paladins.", "A holy metal, for paladins.", opt=True)
    c.a("virentium", "L'alliage de virentium", "Virentium Alloy", ("terramity:virentium_alloy_ingot", 4), "cosmilite", 2,
        "Vert comme la vie, solide comme la pierre.", "Green as life, sturdy as stone.", opt=True)
    c.a("vide", "L'alliage du vide", "Void Alloy", ("terramity:void_alloy", 4), ["cosmilite", "hellspec"], 3,
        "Un métal qui n'existe pas tout à fait.", "A metal that doesn't quite exist.")
    c.a("exodium", "Le superalliage d'exodium", "Exodium Superalloy", ("terramity:exodium_superalloy", 2), ["vide", "i_antiprisme"], 3,
        "Le métal ultime de Terramity.", "Terramity's ultimate metal.")
    c.a("sorcier_exodium", "L'armure du sorcier d'exodium", "The Exodium Warlock Armour",
        ["terramity:exodium_warlock_helmet", "terramity:exodium_warlock_chestplate", "terramity:exodium_warlock_leggings", "terramity:exodium_warlock_boots"],
        "exodium", 4,
        "Celui qui la porte a vu tous les trésors cachés du monde.", "Whoever wears it has seen every hidden treasure in the world.")
    return c


def enchantements(M):
    c = M.chap("enchantements", "lune_mysteres", "Enchantements", "Enchanting", "minecraft:enchanting_table",
               "La magie des livres, poussée jusqu'au bout avec Apotheosis : étagères, gemmes, affixes et reforge.",
               "The magic of books, pushed all the way with Apotheosis: shelves, gems, affixes and reforging.")
    c.sec("La table d'enchantement", "The Enchanting Table")
    c.a("table", "La table d'enchantement", "The Enchanting Table", "minecraft:enchanting_table", (), 1,
        "Un livre, deux diamants, de l'obsidienne : la première magie de tous.", "A book, two diamonds, obsidian: everyone's first magic.")
    c.a("etageres", "Les bibliothèques", "Bookshelves", ("minecraft:bookshelf", 15), "table", 1,
        "Quinze bibliothèques autour de la table, et les enchantements montent.|Avec Apotheosis, chaque étagère a ses propres effets : puissance, qualité, clarté...",
        "Fifteen bookshelves around the table, and the enchantments climb.|With Apotheosis, each shelf has its own effects: power, quality, clarity...")
    c.a("enclume", "L'enclume", "The Anvil", "minecraft:anvil", "table", 1,
        "Combiner, réparer, renommer.", "Combine, repair, rename.")
    c.a("meule", "La meule", "The Grindstone", "minecraft:grindstone", "table", 1,
        "Retirer les enchantements et récupérer un peu d'expérience.", "Remove enchantments and get some experience back.", opt=True)
    c.a("lecture", "Lire les étagères", "Reading the Shelves", M.t_check("J'ai compris les étagères", "I understand the shelves"), "etageres", 0,
        "Apotheosis change la table : chaque bloc autour compte.|Puissance (Eterna) donne le niveau, Quanta la part de hasard, Arcana la rareté. Survole une étagère pour voir ses valeurs.",
        "Apotheosis changes the table: every block around it counts.|Power (Eterna) sets the level, Quanta the randomness, Arcana the rarity. Hover over a shelf to see its values.",
        icon="apotheosis:hellshelf")
    c.sec("Les étagères d'Apotheosis", "Apotheosis Shelves")
    c.a("hellshelf", "L'étagère infernale", "The Hellshelf", ("apotheosis:hellshelf", 4), "lecture", 1,
        "Une étagère du Nether, chaude et puissante.", "A Nether shelf, hot and powerful.")
    c.a("seashelf", "L'étagère marine", "The Seashelf", ("apotheosis:seashelf", 4), "lecture", 1,
        "Une étagère des profondeurs, plus calme et plus précise.", "A shelf from the depths, calmer and more precise.")
    c.a("infusees", "Les étagères infusées", "Infused Shelves", ["apotheosis:infused_hellshelf", "apotheosis:infused_seashelf"], ["hellshelf", "seashelf"], 2,
        "Enchante une étagère, et elle devient bien plus forte.", "Enchant a shelf, and it becomes much stronger.")
    c.a("deepshelf", "L'étagère des abysses", "The Deepshelf", ("apotheosis:deepshelf", 4), "infusees", 2,
        "Elle vient des cités anciennes, là où rôde le Warden.", "It comes from the ancient cities, where the Warden prowls.")
    c.a("endshelf", "L'étagère de l'End", "The Endshelf", ("apotheosis:endshelf", 4), "infusees", 2,
        "Le savoir du bout du monde.", "Knowledge from the end of the world.")
    c.a("draconique", "L'étagère draconique", "The Draconic Endshelf", "apotheosis:draconic_endshelf", "endshelf", 3,
        "Faite avec une tête de dragon. La plus puissante de toutes.", "Made with a dragon head. The most powerful of all.")
    c.a("tresor", "L'étagère aux trésors", "The Treasure Shelf", "apotheosis:treasure_shelf", "deepshelf", 1,
        "Elle laisse passer les enchantements rares, ceux qu'on ne trouve qu'en coffre.", "It lets rare enchantments through, the ones only found in chests.", opt=True)
    c.a("filtre", "L'étagère filtrante", "The Filtering Shelf", "apotheosis:filtering_shelf", "deepshelf", 1,
        "Pose-y des livres : leurs enchantements ne sortiront plus.", "Put books in it: their enchantments will no longer come up.", opt=True)
    c.a("bibliotheque", "La bibliothèque de l'enchanteur", "The Enchantment Library", "apotheosis:library", "endshelf", 2,
        "Elle range tous tes livres enchantés et les combine.", "It stores all your enchanted books and combines them.")
    c.a("bibliotheque_ender", "La bibliothèque de l'Ender", "The Ender Library", "apotheosis:ender_library", "bibliotheque", 1,
        "Plus de place, des niveaux plus hauts.", "More room, higher levels.", opt=True)
    c.sec("Gemmes et affixes", "Gems and Affixes")
    c.a("materiaux", "Les matériaux de récupération", "Salvage Materials", ["apotheosis:salvaging_table", ("apotheosis:common_material", 4)], "table", 1,
        "Le butin d'Apotheosis a une rareté et des affixes. Ce qui ne sert pas se recycle.",
        "Apotheosis loot has a rarity and affixes. What isn't useful gets recycled.")
    c.a("gemme", "Une gemme", "A Gem", "apotheosis:gem", "materiaux", 1,
        "Une pierre qui donne un pouvoir à l'objet où on la sertit.", "A stone that gives a power to the item it is set into.")
    c.a("sertissage", "Le sceau de sertissage", "The Sigil of Socketing", "apotheosis:sigil_of_socketing", "gemme", 1,
        "Pour ajouter un emplacement de gemme à un objet.", "To add a gem socket to an item.")
    c.a("taille", "La table de taille", "The Gem Cutting Table", "apotheosis:gem_cutting_table", "gemme", 2,
        "Trois gemmes identiques en font une plus belle.", "Three identical gems make a finer one.")
    c.a("reforge", "La table de reforge", "The Reforging Table", "apotheosis:reforging_table", "materiaux", 2,
        "Refaire les affixes d'un objet, jusqu'à ce que le hasard sourie.", "Reroll an item's affixes until luck smiles.")
    c.a("rare", "Des matériaux rares", "Rare Materials", ("apotheosis:rare_material", 4), "materiaux", 1,
        "Récupérés sur des objets rares, pour reforger plus haut.", "Salvaged from rare items, to reforge higher.")
    c.a("epique", "Des matériaux épiques", "Epic Materials", ("apotheosis:epic_material", 2), "rare", 2,
        "La récompense des grands combats.", "The reward of great battles.")
    c.a("mythique", "Un matériau mythique", "A Mythic Material", "apotheosis:mythic_material", "epique", 3,
        "Le plus rare de tous. Une arme mythique change une aventure.", "The rarest of all. A mythic weapon changes an adventure.")
    c.a("augmentation", "La table d'augmentation", "The Augmenting Table", "apotheosis:augmenting_table", "rare", 1,
        "Pour améliorer un seul affixe, avec patience.", "To improve a single affix, with patience.", opt=True)
    c.sec("Tomes et charmes", "Tomes and Charms")
    c.a("tome", "Le tome de récupération", "The Scrap Tome", "apotheosis:scrap_tome", "enclume", 1,
        "Arrache un enchantement au hasard d'un objet, pour le garder en livre.", "Tears a random enchantment off an item, to keep it as a book.")
    c.a("extraction", "Le tome d'extraction", "The Extraction Tome", "apotheosis:extraction_tome", "tome", 2,
        "Tous les enchantements, sans détruire l'objet.", "Every enchantment, without destroying the item.")
    c.a("charme", "Le charme de potion", "The Potion Charm", "apotheosis:potion_charm", "table", 1,
        "Une potion qui dure tant que le charme tient.", "A potion that lasts as long as the charm holds.", opt=True)
    c.a("maitre", "Le maître enchanteur", "The Master Enchanter", M.t_check("J'ai enchanté au-delà du niveau 30", "I enchanted beyond level 30"),
        ["draconique", "bibliotheque"], 4,
        "Les livres n'ont plus de secrets pour toi. La Lune sourit aux patients.", "Books hold no more secrets for you. The Moon smiles on the patient.")
    return c


def peches(M):
    c = M.chap("peches", "lune_mysteres", "Péchés et jardins des morts", "Sins and Gardens of the Dead", "sons_of_sins:heart",
               "Sons of Sins et Gardens of the Dead : chair, sang, éther et champignons des âmes. La part la plus sombre de la Lune.",
               "Sons of Sins and Gardens of the Dead: flesh, blood, ether and soul fungi. The darkest side of the Moon.", True)
    c.sec("Chair et sang", "Flesh and Blood")
    c.a("coeur", "Un cœur", "A Heart", "sons_of_sins:heart", (), 1,
        "Les créatures étranges de Sons of Sins laissent des organes. Ils ont leur usage.",
        "Sons of Sins' strange creatures leave organs behind. They have their uses.")
    c.a("muscle", "Muscles et côtes", "Muscles and Ribs", ["sons_of_sins:muscle", "sons_of_sins:ribs"], "coeur", 1,
        "De quoi fabriquer des outils... vivants.", "Enough to make tools... that are alive.")
    c.a("sang", "Le sang", "Blood", "sons_of_sins:bottle_of_blood", "coeur", 1,
        "Une fiole rouge et tiède.", "A warm red vial.")
    c.a("outils_chair", "Les outils de chair", "Flesh Tools", ["sons_of_sins:flesh_sword", "sons_of_sins:flesh_pickaxe"], "muscle", 1,
        "Ils se régénèrent tout seuls. Ne pose pas de questions.", "They regenerate by themselves. Don't ask questions.")
    c.a("os", "Les outils d'os", "Osseous Tools", ["sons_of_sins:osseous_sword", "sons_of_sins:osseous_pickaxe"], "muscle", 1,
        "Durs comme l'os, parce que c'en est.", "Hard as bone, because they are.", opt=True)
    c.a("boucher", "Le boucher", "The Butcher", M.kill("sons_of_sins:butcher", 1, "sons_of_sins:butcher_cleaver"), "sang", 2,
        "Il vit dans l'ombre et n'aime pas les visiteurs.", "He lives in the shadows and doesn't like visitors.")
    c.a("devoreur", "Le dévoreur", "The Devourer", M.kill("sons_of_sins:devourer"), "boucher", 2,
        "Une créature qui n'a jamais assez mangé.", "A creature that has never eaten enough.", opt=True)
    c.sec("L'éther", "Ether")
    c.a("ether", "L'éther cristallisé", "Crystallized Ether", "sons_of_sins:crystallized_ether", "coeur", 1,
        "Une matière entre deux mondes.", "A matter between two worlds.")
    c.a("acier_ame", "L'acier d'âme", "Soul Steel", ("sons_of_sins:soul_steel", 4), "ether", 1,
        "Un métal froid qui garde une âme captive.", "A cold metal that keeps a soul captive.")
    c.a("moteur", "Le moteur à éther", "The Ether Engine", "sons_of_sins:ether_engine", "acier_ame", 2,
        "Il tourne à l'éther, sans un bruit.", "It runs on ether, without a sound.")
    c.a("lanterne", "La lanterne d'éther", "The Ether Lantern", "sons_of_sins:ether_lantern", "ether", 1,
        "Une lumière pâle, qui ne réchauffe pas.", "A pale light, which gives no warmth.", opt=True)
    c.a("epee_ether", "L'épée d'éther", "The Ether Sword", "sons_of_sins:ether_sword", "acier_ame", 2,
        "Une lame qui traverse plus que la chair.", "A blade that cuts through more than flesh.")
    c.a("armure", "L'armure du vestige", "The Remnant Armour",
        ["sons_of_sins:remnant_helmet", "sons_of_sins:remnant_chestplate", "sons_of_sins:remnant_leggings", "sons_of_sins:remnant_boots"], "acier_ame", 2,
        "Ce qui reste des anciens pécheurs.", "What remains of the old sinners.", opt=True)
    c.a("urne", "L'urne", "The Urn", "sons_of_sins:urn", "ether", 1,
        "Pour garder ce qui ne doit pas s'échapper.", "To keep what must not escape.", opt=True)
    c.a("sept", "Les reliques des péchés", "The Relics of Sin", ["sons_of_sins:touch_of_greed", "sons_of_sins:hand_of_riot", "sons_of_sins:sickle_of_struggle"],
        ["epee_ether", "boucher"], 3,
        "Avidité, révolte, lutte : chaque relique porte un péché.", "Greed, riot, struggle: each relic carries a sin.")
    c.sec("Jardins des morts", "Gardens of the Dead")
    c.a("champignon", "Le champignon des âmes", "Soulblight Fungus", "gardens_of_the_dead:soulblight_fungus", (), 1,
        "Gardens of the Dead : des champignons pâles qui poussent dans les vallées des âmes du Nether.",
        "Gardens of the Dead: pale fungi that grow in the Nether's soul valleys.")
    c.a("spores", "Les spores d'âme", "Soul Spores", ("gardens_of_the_dead:soul_spore", 4), "champignon", 1,
        "Elles brillent faiblement, comme des âmes endormies.", "They glow faintly, like sleeping souls.")
    c.a("couronne", "La couronne de cloques", "The Blistercrown", "gardens_of_the_dead:blistercrown", "champignon", 1,
        "Une fleur étrange, belle et inquiétante.", "A strange flower, beautiful and unsettling.", opt=True)
    c.a("roseau", "Le roseau siffleur", "Whistlecane", ("gardens_of_the_dead:whistlecane", 8), "champignon", 1,
        "Le vent y siffle une mélodie triste.", "The wind whistles a sad tune through it.", opt=True)
    return c
