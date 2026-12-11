"""L'Equinoxe : aventure et combat - bestiaire, boss, equipement, armes a feu, Eternite. Voir quetes_equinoxe.py."""


def bestiaire(M):
    c = M.chap("bestiaire", "equinoxe_bestiaire", "Trésors de créatures", "Creature Treasures", "alexsmobs:animal_dictionary",
               "Alex's Mobs, Mowzie's Mobs, Aquamirae, Savage and Ravage, Sons of Sins : les créatures du monde et leurs trésors.",
               "Alex's Mobs, Mowzie's Mobs, Aquamirae, Savage and Ravage, Sons of Sins: the world's creatures and their treasures.", True)
    c.free = True
    c.sec("Le dictionnaire des animaux", "The Animal Dictionary")
    c.a("dictionnaire", "Le dictionnaire des animaux", "The Animal Dictionary", "alexsmobs:animal_dictionary", (), 1,
        "Alex's Mobs ajoute des dizaines d'animaux. Ce livre les décrit tous.", "Alex's Mobs adds dozens of animals. This book describes them all.")
    c.a("plume_emeu", "Une plume d'émeu", "An Emu Feather", "alexsmobs:emu_feather", "dictionnaire", 1,
        "Les émeus courent vite et esquivent les flèches.", "Emus run fast and dodge arrows.")
    c.a("fourrure_ours", "La fourrure d'ours", "Bear Fur", "alexsmobs:bear_fur", "dictionnaire", 1,
        "Le grizzly adore le miel. Ne t'interpose pas.", "Grizzlies love honey. Don't get in the way.")
    c.a("ecaille_croco", "L'écaille de crocodile", "A Crocodile Scute", ("alexsmobs:crocodile_scute", 4), "dictionnaire", 1,
        "Elle fait un plastron solide.", "It makes a sturdy chestplate.")
    c.a("plastron_croco", "Le plastron de crocodile", "The Crocodile Chestplate", "alexsmobs:crocodile_chestplate", "ecaille_croco", 1,
        "Nager plus vite et mieux résister.", "Swim faster and take hits better.")
    c.a("bois_elan", "Les bois d'élan", "Moose Antlers", "alexsmobs:moose_antler", "dictionnaire", 1,
        "L'élan des forêts froides en change chaque année.", "The cold-forest moose sheds them every year.")
    c.a("dent_requin", "Une dent de requin", "A Shark Tooth", "alexsmobs:shark_tooth", "dictionnaire", 1,
        "Le requin-marteau rôde dans les océans chauds.", "The hammerhead shark prowls warm oceans.")
    c.a("plumes_roadrunner", "Les bottes de géocoucou", "Roadrunner Boots", "alexsmobs:roadrunner_boots", "plume_emeu", 2,
        "Courir dans le désert comme le vent.", "Run across the desert like the wind.")
    c.a("gant_fauconnerie", "Le gant de fauconnier", "The Falconry Glove", "alexsmobs:falconry_glove", "dictionnaire", 1,
        "Apprivoise un faucon et emmène-le chasser.", "Tame a falcon and take it hunting.", opt=True)
    c.a("ambre_gris", "L'ambre gris", "Ambergris", "alexsmobs:ambergris", "dent_requin", 2,
        "Laissé par le cachalot. Un trésor des mers.", "Left by the sperm whale. A treasure of the seas.")
    c.a("ver_vide", "L'œil du ver du vide", "The Void Worm Beak", "alexsmobs:void_worm_beak", "ambre_gris", 3,
        "Le ver du vide se cache sous les îles de l'End. Son bec ouvre des portails.", "The void worm hides beneath the End islands. Its beak opens portals.")
    c.sec("Mowzie's Mobs", "Mowzie's Mobs")
    c.a("lance_tribale", "La lance tribale", "The Tribal Spear", "mowziesmobs:spear", (), 1,
        "Les guerriers Umvuthana vivent dans la savane, autour de leur chef masqué.", "Umvuthana warriors live in the savanna, around their masked chief.")
    c.a("masque", "Un masque Umvuthana", "An Umvuthana Mask", "mowziesmobs:umvuthana_mask_fury", "lance_tribale", 1,
        "Porte-le et les guerriers te prennent pour l'un des leurs.", "Wear it and the warriors take you for one of their own.")
    c.a("sol_visage", "Le masque solaire", "The Sol Visage", "mowziesmobs:sol_visage", "masque", 3,
        "Le chef Umvuthi le porte. Il commande la lumière du soleil.", "Chief Umvuthi wears it. It commands the light of the sun.")
    c.a("sarbacane", "La sarbacane", "The Blowgun", "mowziesmobs:blowgun", "lance_tribale", 1,
        "Des fléchettes empoisonnées, silencieuses.", "Silent, poisoned darts.")
    c.a("gantelet", "Le gantelet de la Terre", "The Earthrend Gauntlet", "mowziesmobs:earthrend_gauntlet", (), 3,
        "Le Sculpteur garde le sommet d'une tour de pierre. Son gantelet soulève la roche.", "The Sculptor guards the top of a stone tower. Its gauntlet lifts rock.")
    c.a("croc_naga", "Le croc de la naga des mers", "The Naga Fang", "mowziesmobs:naga_fang", (), 2,
        "La naga des falaises crache de l'acide. Ses crocs font une dague redoutable.", "The cliff naga spits acid. Its fangs make a fearsome dagger.")
    c.a("gelee", "La gelée lumineuse", "Glowing Jelly", "mowziesmobs:glowing_jelly", (), 1,
        "Les grottols, petites créatures de cristal, en laissent derrière eux.", "Grottols, little crystal creatures, leave it behind.", opt=True)
    c.sec("Les mers glacées", "The Frozen Seas")
    c.a("coffre_gele", "Un coffre gelé", "A Frozen Chest", "aquamirae:frozen_key", (), 1,
        "Aquamirae : les mers glacées cachent des épaves et des coffres gelés.|Les clés gelées ouvrent les coffres des épaves.",
        "Aquamirae: the frozen seas hide shipwrecks and frozen chests.|Frozen keys open the shipwreck chests.")
    c.a("spinefish", "Le poisson-épine", "Spinefish", "aquamirae:cooked_spinefish", "coffre_gele", 1,
        "Un poisson des eaux glacées, bon grillé.", "A fish of icy waters, good grilled.")
    c.a("rose_labyrinthe", "La rose du labyrinthe", "The Maze Rose", "aquamirae:maze_rose", "coffre_gele", 2,
        "La Mère du labyrinthe garde ses enfants sous la glace.", "The Maze Mother guards her children beneath the ice.")
    c.a("terrible", "L'armure terrible", "The Terrible Armor", "aquamirae:terrible_chestplate", "rose_labyrinthe", 2,
        "Faite des restes des créatures des abysses.", "Made from the remains of abyssal creatures.")
    c.a("abyssale", "L'armure abyssale", "Abyssal Armor", "aquamirae:abyssal_brigantine", "terrible", 3,
        "La plus belle armure des mers glacées.", "The finest armor of the frozen seas.")
    c.sec("Bandits et sans-cœur", "Raiders and the Heartless")
    c.a("ravageur", "Le bourreau des pillards", "The Executioner", "savage_and_ravage:cleaver_of_beheading", (), 2,
        "Savage and Ravage : les pillards ont de nouveaux alliés, comme le bourreau et sa lourde hache.",
        "Savage and Ravage: illagers have new allies, like the executioner and his heavy cleaver.")
    c.a("griefer", "L'armure de griefer", "Griefer Armor", "savage_and_ravage:griefer_chestplate", "ravageur", 1,
        "Faite avec des spores de creeper. Elle résiste aux explosions.", "Made with creeper spores. It resists explosions.")
    c.a("baguette_gel", "La baguette de gel", "The Wand of Freezing", "savage_and_ravage:wand_of_freezing", "ravageur", 1,
        "Elle gèle l'eau et les ennemis.", "It freezes water and enemies.", opt=True)
    c.a("ame_acier", "L'acier d'âme", "Soul Steel", ("sons_of_sins:soul_steel", 4), (), 1,
        "Sons of Sins : des créatures nées des péchés, qui laissent des trésors macabres.", "Sons of Sins: creatures born of sins, leaving macabre treasures behind.")
    c.a("ether", "L'épée d'éther", "The Ether Sword", "sons_of_sins:ether_sword", "ame_acier", 2,
        "Forgée avec de l'éther cristallisé.", "Forged with crystallised ether.")
    c.a("chasseur", "Grand chasseur", "Great Hunter", M.t_check("J'ai tout chassé", "I've hunted it all"),
        ["ver_vide", "sol_visage", "gantelet", "abyssale", "ether"], 4,
        "Le dictionnaire est plein de tes notes, et ton mur de tes trophées.", "The dictionary is full of your notes, and your wall full of your trophies.")
    return c


def boss(M):
    c = M.chap("boss", "equinoxe_aventure", "Les grands ennemis", "The Great Foes", "minecraft:dragon_head",
               "Les boss du monde, à affronter de préférence en équipe.", "The world's bosses, best faced as a team.", True)
    k = M.kill
    c.free = True
    c.sec("Le monde d'en haut", "The Overworld")
    c.a("gardien", "Le grand gardien", "The Elder Guardian", k("minecraft:elder_guardian", 1, "minecraft:prismarine_shard"), (), 2,
        "Au fond des monuments marins, un vieux poisson très grognon.", "At the bottom of ocean monuments, a very grumpy old fish.")
    c.a("wither", "Le Wither", "The Wither", k("minecraft:wither", 1, "minecraft:wither_skeleton_skull"), (), 3,
        "Trois crânes, du sable des âmes, et une très mauvaise idée.|Combats-le loin de ta base. Très loin.",
        "Three skulls, soul sand, and a very bad idea.|Fight it far from your base. Very far.")
    c.a("dragon", "Le dragon de l'End", "The Ender Dragon", k("minecraft:ender_dragon", 1, "minecraft:dragon_egg"), (), 3,
        "Elle règne sur l'End depuis toujours. Plus pour longtemps.", "She has ruled the End forever. Not for much longer.")
    c.a("warden", "Le Warden", "The Warden", k("minecraft:warden", 1, "minecraft:echo_shard"), (), 3,
        "Il ne voit rien. Il entend tout. Marche doucement.", "It sees nothing. It hears everything. Tread softly.", opt=True)
    c.a("wroughtnaut", "Le Wroughtnaut ferreux", "The Ferrous Wroughtnaut", k("mowziesmobs:ferrous_wroughtnaut", 1, "mowziesmobs:wrought_axe"), (), 2,
        "Une armure vide qui garde son donjon souterrain. Frappe-le dans le dos.", "An empty suit of armor guarding its underground lair. Hit it in the back.")
    c.a("frostmaw", "Le Frostmaw", "The Frostmaw", k("mowziesmobs:frostmaw", 1, "mowziesmobs:ice_crystal"), (), 2,
        "Il dort dans la neige. Mieux vaut ne pas le réveiller... sauf si on veut son cristal.",
        "It sleeps in the snow. Best not to wake it... unless you want its crystal.")
    c.a("umvuthi", "Le chef Umvuthi", "Chief Umvuthi", k("mowziesmobs:umvuthi", 1, "mowziesmobs:sol_visage"), "wroughtnaut", 2,
        "Au cœur du village de la savane, le chef masqué invoque le soleil.", "At the heart of the savanna village, the masked chief calls upon the sun.")
    c.a("sculpteur", "Le Sculpteur", "The Sculptor", k("mowziesmobs:sculptor", 1, "mowziesmobs:earthrend_gauntlet"), "wroughtnaut", 2,
        "Il faut grimper sa tour pendant qu'il la fait trembler.", "You have to climb its tower while it makes it shake.")
    c.a("executeur", "Le bourreau", "The Executioner", k("savage_and_ravage:executioner", 1, "savage_and_ravage:cleaver_of_beheading"), "gardien", 2,
        "Il accompagne les grands raids des pillards.", "It joins the illagers' great raids.", opt=True)
    c.sec("Sous les mers et sous terre", "Beneath Sea and Stone")
    c.a("cornelia", "La capitaine Cornelia", "Captain Cornelia", k("aquamirae:captain_cornelia", 1, "aquamirae:ship_graveyard_echo"), (), 2,
        "Sur son navire fantôme des mers glacées, elle cherche encore son équipage.", "On her ghost ship in the frozen seas, she still searches for her crew.")
    c.a("mere_labyrinthe", "La Mère du labyrinthe", "The Maze Mother", k("aquamirae:maze_mother", 1, "aquamirae:maze_rose"), "cornelia", 2,
        "Une créature immense sous la banquise.", "An immense creature beneath the pack ice.")
    c.a("hullbreaker", "Le Brise-coque", "The Hullbreaker", k("alexscaves:hullbreaker", 1, "alexscaves:submarine"), "cornelia", 3,
        "Le monstre du fond des abysses d'Alex's Caves. Les sous-marins tremblent.", "The monster at the bottom of Alex's Caves' abyss. Submarines tremble.")
    c.a("tremorzilla", "Le Tremorzilla", "The Tremorzilla", k("alexscaves:tremorzilla", 1, "alexscaves:uranium"), "hullbreaker", 3,
        "Un dinosaure nucléaire. On peut l'apprivoiser, paraît-il.", "A nuclear dinosaur. They say it can be tamed.", opt=True)
    c.a("gardien_oublie", "Le gardien oublié", "The Forgotten Guardian", k("undergarden:forgotten_guardian", 1, "undergarden:forgotten_ingot"), (), 2,
        "Il veille sur les ruines de l'Undergarden depuis toujours.", "It has watched over the Undergarden ruins since forever.")
    c.a("rodeur", "Le rôdeur du silence", "The Stalker", k("deeperdarker:stalker", 1, "deeperdarker:soul_crystal"), "gardien_oublie", 2,
        "Dans l'Autre Côté, quelque chose te suit.", "In the Otherside, something is following you.")
    c.sec("La Forêt du Crépuscule", "The Twilight Forest")
    c.a("naga", "La Naga", "The Naga", k("twilightforest:naga", 1, "twilightforest:naga_scale"), (), 2,
        "La gardienne de la cour de la Forêt du Crépuscule. Elle ouvre la voie aux autres.", "The guardian of the Twilight Forest courtyard. It opens the way to the others.")
    c.a("liche", "La Liche", "The Lich", k("twilightforest:lich", 1, "twilightforest:lich_tower_miniature_structure"), "naga", 2,
        "Au sommet de sa tour, elle se cache derrière ses copies.", "At the top of its tower, it hides behind its copies.")
    c.a("minoshroom", "Le Minoshroom", "The Minoshroom", k("twilightforest:minoshroom", 1, "twilightforest:mazebreaker_pickaxe"), "liche", 2,
        "Au cœur du labyrinthe, une vache très, très en colère.", "At the heart of the labyrinth, a very, very angry cow.")
    c.a("hydre", "L'Hydre", "The Hydra", k("twilightforest:hydra", 1, "twilightforest:fiery_blood"), "minoshroom", 3,
        "Trois têtes, un marais de feu, et zéro patience.", "Three heads, a fire swamp, and zero patience.")
    c.a("chevalier", "Les chevaliers fantômes", "The Knight Phantoms", k("twilightforest:knight_phantom", 6, "twilightforest:knightmetal_ingot"), "hydre", 2,
        "Six chevaliers défendent le tombeau de la colline.", "Six knights defend the hill tomb.")
    c.a("ur_ghast", "L'Ur-Ghast", "The Ur-Ghast", k("twilightforest:ur_ghast", 1, "twilightforest:fiery_tears"), "chevalier", 3,
        "Au sommet de la tour noire, ses larmes brûlent.", "At the top of the dark tower, its tears burn.")
    c.a("yeti_alpha", "Le Yéti Alpha", "The Alpha Yeti", k("twilightforest:alpha_yeti", 1, "twilightforest:alpha_yeti_fur"), "liche", 2,
        "Le roi des grottes de glace.", "The king of the ice caves.")
    c.a("reine", "La Reine des neiges", "The Snow Queen", k("twilightforest:snow_queen", 1, "twilightforest:ice_bomb"), "yeti_alpha", 3,
        "Le palais de glace a une maîtresse, et elle n'aime pas les visiteurs.", "The ice palace has a mistress, and she doesn't like visitors.")
    c.sec("Le ciel", "The Sky")
    c.a("slider", "Le Slider", "The Slider", k("aether:slider", 1, "aether:bronze_dungeon_key"), (), 2,
        "Un bloc de pierre géant qui glisse. Frappe-le avec une pioche.", "A giant sliding stone block. Hit it with a pickaxe.")
    c.a("valkyrie", "La Reine des Valkyries", "The Valkyrie Queen", k("aether:valkyrie_queen", 1, "aether:silver_dungeon_key"), "slider", 2,
        "Dans le temple d'argent de l'Aether, elle attend un adversaire digne d'elle.", "In the Aether's silver temple, she awaits a worthy opponent.")
    c.a("esprit_soleil", "L'Esprit du Soleil", "The Sun Spirit", k("aether:sun_spirit", 1, "aether:gold_dungeon_key"), "valkyrie", 3,
        "Le maître de l'Aether, plus près du soleil que quiconque. Le symbole même de la Voie du Soleil.",
        "The master of the Aether, closer to the sun than anyone. The very symbol of the Path of the Sun.")
    c.a("roi_baleines", "Le roi des baleines", "The Aerwhale King", k("lost_aether_content:aerwhale_king", 1, "lost_aether_content:platinum_key"), "esprit_soleil", 3,
        "Le dernier gardien des cieux.", "The last guardian of the skies.", opt=True)
    c.a("leviathan", "Le Léviathan du vide", "The Void Leviathan", k("enlightened_end:void_leviathan", 1, "enlightened_end:adamantite_ingot"), "dragon", 3,
        "Il nage dans le vide sous les îles de l'End.", "It swims in the void beneath the End islands.", opt=True)
    c.a("legende", "Une légende vivante", "A Living Legend", M.t_check("Je suis une légende", "I am a legend"), ["wither", "dragon", "ur_ghast", "reine", "esprit_soleil"], 4,
        "On racontera tes combats au coin du feu, dans chaque colonie du monde.", "Your battles will be told by the fireside in every colony in the world.")
    return c


def equipement(M):
    c = M.chap("equipement", "equinoxe_aventure", "Forge et équipement", "Forge and Gear", "tetra:basic_workbench",
               "Tetra, Artifacts et les bijoux : des armes et des outils sur mesure, et des trinkets aux pouvoirs étranges.",
               "Tetra, Artifacts and charms: custom-made weapons and tools, and trinkets with strange powers.", True)
    c.sec("Tetra", "Tetra")
    c.a("etabli", "L'établi de Tetra", "The Tetra Workbench", "tetra:basic_workbench", (), 1,
        "Clic droit sur un établi avec un marteau... ou fabrique-le. Ici, chaque outil se construit pièce par pièce.",
        "Here every tool is built piece by piece, from blade to handle.")
    c.a("marteau", "Le marteau de forge", "The Forging Hammer", "tetra:hammer_base", "etabli", 1,
        "Pour les améliorations qui demandent de la force.", "For upgrades that need some muscle.")
    c.a("geode", "Une géode", "A Geode", "tetra:geode", "etabli", 1,
        "Casse de la pierre, parfois une géode apparaît. Dedans : des cristaux purs.", "Break stone and sometimes a geode appears. Inside: pristine crystals.")
    c.a("cristal_pur", "Un cristal parfait", "A Pristine Crystal", "tetra:pristine_lapis", "geode", 1,
        "Il améliore les outils de Tetra.", "It improves Tetra tools.")
    c.a("parchemin", "Un parchemin de schéma", "A Schematic Scroll", "tetra:scroll_rolled", "etabli", 1,
        "Les parchemins enseignent de nouvelles formes d'armes.", "Scrolls teach new weapon designs.")
    c.a("ferraille", "La ferraille ancienne", "Metal Scrap", ("tetra:metal_scrap", 4), "etabli", 1,
        "Trouvée dans les ruines de la forge oubliée, dans les profondeurs.", "Found in the ruins of the forgotten forge, deep underground.")
    c.a("forge_oubliee", "La forge oubliée", "The Forged Workbench", "tetra:forged_workbench", "ferraille", 2,
        "Les anciens savaient forger des choses que nous avons oubliées.", "The ancients knew how to forge things we've forgotten.")
    c.a("holosphere", "La holosphère", "The Holosphere", "tetra:holo", "forge_oubliee", 3,
        "Elle analyse les objets et révèle des plans perdus.", "It analyses items and reveals lost blueprints.")
    c.a("extracteur", "L'extracteur du noyau", "The Core Extractor", "tetra:core_extractor", "forge_oubliee", 2,
        "Une machine ancienne qui creuse jusqu'au fond du monde.", "An ancient machine that digs to the bottom of the world.", opt=True)
    c.a("tendon", "Le tendon de dragon", "Dragon Sinew", "tetra:dragon_sinew", "forge_oubliee", 2,
        "Le dragon de l'End en laisse un. Il fait les meilleures cordes d'arc.", "The Ender Dragon leaves one. It makes the best bowstrings.")
    c.sec("Les artefacts", "Artifacts")
    c.a("echarpe", "L'écharpe porte-bonheur", "The Lucky Scarf", "artifacts:lucky_scarf", (), 1,
        "Les artefacts se trouvent dans les coffres des structures. Celui-ci améliore la fortune.",
        "Artifacts are found in structure chests. This one boosts fortune.")
    c.a("chaussures", "Les chaussures de course", "Running Shoes", "artifacts:running_shoes", "echarpe", 1,
        "Sprinter plus vite, monter les blocs sans sauter.", "Sprint faster, step up blocks without jumping.")
    c.a("bouteille_nuage", "Le nuage en bouteille", "Cloud in a Bottle", "artifacts:cloud_in_a_bottle", "echarpe", 1,
        "Un double saut. Comme par magie.", "A double jump. As if by magic.")
    c.a("tuba", "Le tuba", "The Snorkel", "artifacts:snorkel", "echarpe", 1,
        "Respirer sous l'eau un long moment.", "Breathe underwater for a long time.")
    c.a("griffes", "Les griffes de fouisseur", "Digging Claws", "artifacts:digging_claws", "echarpe", 1,
        "Creuser plus vite à mains nues.", "Dig faster bare-handed.")
    c.a("parapluie", "Le parapluie", "The Umbrella", "artifacts:umbrella", "echarpe", 1,
        "Il ralentit les chutes. Et il protège de la pluie, bien sûr.", "It slows your fall. And keeps the rain off, of course.", opt=True)
    c.a("crane_obsidienne", "Le crâne d'obsidienne", "The Obsidian Skull", "artifacts:obsidian_skull", "chaussures", 2,
        "Une résistance au feu quand on prend feu.", "Fire resistance when you catch fire.")
    c.a("coeur_cristal", "Le cœur de cristal", "The Crystal Heart", "artifacts:crystal_heart", "crane_obsidienne", 2,
        "Deux cœurs de plus. Pour toujours.", "Two extra hearts. Forever.")
    c.a("gant_vampire", "Le gant vampirique", "The Vampiric Glove", "artifacts:vampiric_glove", "crane_obsidienne", 2,
        "Chaque coup te soigne un peu.", "Every hit heals you a little.")
    c.a("totem_chorus", "Le totem chorus", "The Chorus Totem", "artifacts:chorus_totem", "coeur_cristal", 2,
        "Il te téléporte loin du danger au lieu de mourir.", "It teleports you away from danger instead of dying.")
    c.a("emplacements", "Des emplacements de bijoux", "Charm Slots", M.t_check("J'ai équipé trois bijoux", "I equipped three charms"), "echarpe", 0,
        "Curios : les bijoux se portent dans des emplacements à part (collier, anneaux, ceinture...). Ouvre-les depuis l'inventaire.",
        "Curios: charms go in their own slots (necklace, rings, belt...). Open them from the inventory.")
    c.sec("Armures diverses", "Assorted Armor")
    c.a("netherite_armure", "L'armure de netherite", "Netherite Armor", ["minecraft:netherite_helmet", "minecraft:netherite_chestplate",
                                                                         "minecraft:netherite_leggings", "minecraft:netherite_boots"], "emplacements", 3,
        "La meilleure armure vanilla. Le point de départ des grandes aventures.", "The best vanilla armor. The starting point for great adventures.")
    c.a("cosmetique", "L'armure cosmétique", "Cosmetic Armor", M.t_check("J'ai choisi mon style", "I picked my style"), "netherite_armure", 0,
        "Cosmetic Armor : porte la meilleure armure tout en montrant celle que tu préfères. Les cases sont dans l'inventaire.",
        "Cosmetic Armor: wear the best armor while showing the one you like. The slots are in the inventory.")
    c.a("forgeron", "Le grand forgeron", "The Master Smith", M.t_check("Mon équipement est parfait", "My gear is perfect"),
        ["holosphere", "tendon", "totem_chorus", "gant_vampire", "netherite_armure"], 4,
        "Chaque pièce de ton équipement a une histoire. Et toutes finissent bien.", "Every piece of your gear has a story. And they all end well.")
    return c


def armes(M):
    c = M.chap("armes", "equinoxe_aventure", "Armes à feu", "Firearms", "tacz:gun_smith_table",
               "TaCZ : pistolets, fusils et accessoires, à fabriquer à l'établi d'armurier.",
               "TaCZ: pistols, rifles and attachments, crafted at the gunsmith table.", True)
    c.sec("L'armurerie", "The Armory")
    c.a("etabli", "L'établi d'armurier", "The Gunsmith Table", "tacz:gun_smith_table", (), 1,
        "Tout commence ici : armes, munitions et accessoires se fabriquent à cet établi.|Les recettes demandent du fer, du cuivre, de la poudre et de la redstone.",
        "Everything starts here: guns, ammo and attachments are crafted at this table.|Recipes need iron, copper, gunpowder and redstone.")
    c.a("etabli_a", "L'établi de munitions", "The Ammo Workbench", "tacz:workbench_a", "etabli", 1,
        "Un établi pour produire des munitions en série.", "A workbench for mass-producing ammunition.",
        icon=("tacz:workbench_a", {"BlockId": "tacz:ammo_workbench"}))
    c.a("etabli_b", "L'établi d'accessoires", "The Attachment Workbench", "tacz:workbench_b", "etabli", 1,
        "Viseurs, silencieux, poignées : tout ce qui améliore une arme.", "Scopes, suppressors, grips: everything that improves a gun.",
        icon=("tacz:workbench_b", {"BlockId": "tacz:attachment_workbench"}))
    c.a("etabli_c", "L'établi lourd", "The Heavy Workbench", "tacz:workbench_c", "etabli_a", 2,
        "Pour les armes les plus lourdes.", "For the heaviest weapons.",
        icon=("tacz:modern_kinetic_gun", {"GunId": "tacz:m249"}))
    c.a("arme", "Ta première arme", "Your First Gun", "tacz:modern_kinetic_gun", "etabli", 2,
        "N'importe laquelle fera l'affaire pour commencer. &eR&r pour recharger, clic droit pour viser.",
        "Any gun will do to start. &eR&r to reload, right-click to aim.",
        icon=("tacz:modern_kinetic_gun", {"GunId": "tacz:glock_17"}))
    c.a("munitions", "Des munitions", "Ammunition", "tacz:ammo", "etabli_a", 1,
        "Chaque arme a son calibre. L'info-bulle de l'arme l'indique.", "Each gun has its calibre. The gun's tooltip shows it.",
        icon=("tacz:ammo", {"AmmoId": "tacz:9mm"}))
    c.a("boite_munitions", "La boîte de munitions", "The Ammo Box", "tacz:ammo_box", "munitions", 1,
        "Range toutes tes munitions au même endroit.", "Keeps all your ammo in one place.")
    c.a("accessoire", "Un accessoire", "An Attachment", "tacz:attachment", "etabli_b", 1,
        "Clic droit sur l'arme avec la touche d'accessoires (&eZ&r) pour l'équiper.", "Use the attachment key (&eZ&r) on the gun to equip it.",
        icon=("tacz:attachment", {"AttachmentId": "tacz:scope_acog_ta31"}))
    c.a("grenade", "La cible d'entraînement", "The Practice Target", "tacz:target", "etabli_c", 1,
        "Pour régler sa visée sans gaspiller de munitions.", "To tune your aim without wasting ammo.")
    c.a("cible", "Le stand de tir", "The Shooting Range", "tacz:target", "arme", 1,
        "Une cible pour régler ta visée sans gaspiller de monstres.", "A target to tune your aim without wasting monsters.")
    c.a("ratelier", "Le râtelier d'armes", "The Gun Pegboard", "tacz:gun_pegboard", "arme", 1,
        "Expose ta collection au mur.", "Show off your collection on the wall.", opt=True)
    c.a("vitrine", "La vitrine d'armes", "The Gun Display Case", "tacz:gun_display_case", "ratelier", 1,
        "Pour ta pièce la plus précieuse.", "For your most precious piece.", opt=True)
    c.a("stockage", "Le coffre à munitions", "The Ammo Storage", "tacz:ammo_storage", "boite_munitions", 1,
        "Un coffre fait pour les munitions.", "A chest made for ammunition.")
    c.a("tireur", "Tireur d'élite", "Sharpshooter", M.t_check("Je vise juste", "My aim is true"), ["accessoire", "grenade", "cible", "stockage"], 3,
        "Un tir, une cible. Le soleil se reflète sur ta lunette.", "One shot, one target. The sun glints off your scope.")
    return c


def eternite(M):
    c = M.chap("eternite", "equinoxe_aventure", M.C.degrade("L'Éternité"), M.C.degrade("Eternity"), "minecraft:nether_star",
               "Le chapitre final : réunir le meilleur du Soleil, de la Lune et de l'Équinoxe.",
               "The final chapter: bring together the best of the Sun, the Moon and the Equinox.")
    c.a("part_soleil", M.SOL + "La part du Soleil", M.SOL + "The Sun's Share", [("create:precision_mechanism", 4), "mekanism:ultimate_control_circuit",
                                                                              "ae2:singularity", "ad_astra:calorite_ingot"], (), 3,
        "Le savoir des machines, de la rotation à la conquête des étoiles.", "The knowledge of machines, from rotation to conquering the stars.")
    c.a("part_lune", M.LUNE + "La part de la Lune", M.LUNE + "The Moon's Share", ["botania:terrasteel_ingot", "ars_nouveau:archmage_spell_book",
                                                                                 "malum:block_of_soul_stained_steel", "forbidden_arcanus:stellarite_piece"], (), 3,
        "Le savoir des mystères, du mana aux âmes.", "The knowledge of mysteries, from mana to souls.")
    c.a("part_equinoxe", M.C.degrade("La part de l'Équinoxe"), M.C.degrade("The Equinox's Share"), ["minecraft:nether_star", "minecraft:dragon_egg",
                                                                                       "twilightforest:fiery_ingot", "minecraft:totem_of_undying"], (), 3,
        "Les trophées de tes plus grands combats.", "The trophies of your greatest battles.")
    c.a("part_mondes", M.C.degrade("La part des mondes"), M.C.degrade("The Worlds' Share"), ["aether:phoenix_chestplate", "deeperdarker:soul_elytra",
                                                                                "undergarden:forgotten_ingot", "the_bumblezone:essence_of_the_bees"], (), 3,
        "Un souvenir de chaque monde visité.", "A keepsake from every world you visited.", opt=True)
    c.a("eternite", M.C.degrade("L'Éternité"), M.C.degrade("Eternity"), M.t_check("Pour toujours", "Forever"), ["part_soleil", "part_lune", "part_equinoxe"], 4,
        "Le soleil se lève, la lune se couche, et tout recommence. Ce monde est le tien, pour toujours.|Merci d'avoir joué à Eternal Craft.",
        "The sun rises, the moon sets, and it all begins again. This world is yours, forever.|Thank you for playing Eternal Craft.")
    return c
