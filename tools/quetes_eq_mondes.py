"""L'Equinoxe : les autres mondes - exploration et dimensions. Voir quetes_equinoxe.py."""


def exploration(M):
    c = M.chap("exploration", "equinoxe_mondes", "Exploration", "Exploration", "minecraft:compass",
               "Grottes, structures, autres dimensions : le monde est plus grand qu'il n'y paraît.",
               "Caves, structures, other dimensions: the world is bigger than it looks.")
    c.sec("Partir à l'aventure", "Setting Out")
    c.a("boussole", "La boussole des biomes", "The Nature's Compass", "naturescompass:naturescompass", (), 1,
        "Elle indique le chemin vers n'importe quel biome. Pratique pour les cueilleurs de fleurs rares.",
        "It points the way to any biome. Handy for rare-flower pickers.")
    c.a("carte_vide", "Une carte vierge", "An Empty Map", "minecraft:map", (), 1,
        "Les cartes au trésor des grottes d'Alex et les cartes d'exploration des cartographes mènent loin.",
        "Alex's Caves treasure maps and cartographers' explorer maps lead far away.")
    c.a("longue_vue", "La longue-vue", "The Spyglass", "minecraft:spyglass", "carte_vide", 1,
        "Repérer une tour au loin avant de s'y aventurer.", "Spot a tower in the distance before venturing there.")
    c.a("grottes", "Les grottes d'Alex", "Alex's Caves", [("alexscaves:galena", 8), ("alexscaves:raw_scarlet_neodymium", 4)], "boussole", 1,
        "Les cartes au trésor des grottes mènent vers des cavernes magnétiques, primordiales ou toxiques.|La galène vient des Forlorn Hollows, le néodyme des grottes magnétiques.",
        "Cave treasure maps lead to magnetic, primordial or toxic caverns.|Galena comes from the Forlorn Hollows, neodymium from the magnetic caves.")
    c.sec("Les structures", "Structures")
    c.a("butin", "Un coffre pour chacun", "A Chest for Everyone", "minecraft:chest", "carte_vide", 1,
        "Lootr : chaque joueur a son propre butin dans les coffres des structures. Personne n'arrive « trop tard ».",
        "Lootr: every player gets their own loot in structure chests. Nobody is ever \"too late\".")
    c.a("donjon", "Un donjon de YUNG", "A YUNG's Dungeon", M.t_check("J'ai exploré un donjon", "I explored a dungeon"), "butin", 1,
        "YUNG's Better Dungeons : catacombes, forteresses de squelettes et repaires d'araignées.",
        "YUNG's Better Dungeons: catacombs, skeleton fortresses and spider lairs.")
    c.a("temple", "Les temples oubliés", "Forgotten Temples", M.t_check("J'ai pillé un temple", "I raided a temple"), "donjon", 1,
        "Temples du désert et de la jungle, repensés et bien plus piégés.", "Desert and jungle temples, redesigned and far more trapped.")
    c.a("forteresse", "Le fort de l'Ender", "The Stronghold", "minecraft:ender_eye", "donjon", 2,
        "Lance un œil de l'Ender et suis-le. Il te mène sous terre, vers le portail de l'End.",
        "Throw an eye of ender and follow it. It leads you underground, to the End portal.")
    c.a("valhelsia", "Les ruines de Valhelsia", "The Valhelsia Ruins", M.t_check("J'ai trouvé une ruine", "I found a ruin"), "butin", 1,
        "Valhelsia Structures : tours de mage, châteaux et maisons de sorcières.", "Valhelsia Structures: wizard towers, castles and witch huts.")
    c.a("gobelin", "Le marchand gobelin", "The Goblin Trader", "minecraft:emerald", "valhelsia", 1,
        "Goblin Traders : de petits marchands cachés sous terre, qui échangent des objets rares contre des émeraudes.",
        "Goblin Traders: little merchants hidden underground who trade rare items for emeralds.")
    c.a("artefact", "Un artefact", "An Artifact", M.t_tag("curios:charm", 1, "artifacts:lucky_scarf", "Un bijou", "A charm"), "temple", 2,
        "Artifacts : des bijoux trouvés dans les coffres et les campements, chacun avec un pouvoir. Méfie-toi des coffres qui ont des dents.",
        "Artifacts: trinkets found in chests and campsites, each with a power. Beware of chests with teeth.")
    c.sec("Les autres mondes", "Other Worlds")
    c.a("nether", "Le Nether", "The Nether", M.t_dim("minecraft:the_nether", "minecraft:obsidian"), "boussole", 2,
        "Un monde de feu, de lave et de forteresses.|Un portail d'obsidienne, un briquet, et beaucoup de prudence.",
        "A world of fire, lava and fortresses.|An obsidian portal, a flint and steel, and a lot of caution.")
    c.a("crepuscule", "La Forêt du Crépuscule", "The Twilight Forest", M.t_dim("twilightforest:twilight_forest", "twilightforest:twilight_portal_miniature_structure"),
        "boussole", 2, "Un monde où le soleil ne se lève jamais tout à fait.|Jette un diamant dans un bassin d'eau entouré de fleurs.",
        "A world where the sun never quite rises.|Throw a diamond into a pool of water surrounded by flowers.")
    c.a("aether", "L'Aether", "The Aether", M.t_dim("aether:the_aether", "minecraft:glowstone"), "boussole", 2,
        "Des îles flottantes, au-dessus des nuages, plus près du soleil.|Un portail en pierre lumineuse, allumé avec un seau d'eau.",
        "Floating islands above the clouds, closer to the sun.|A glowstone portal, lit with a water bucket.")
    c.a("undergarden", "L'Undergarden", "The Undergarden", M.t_dim("undergarden:undergarden", "undergarden:catalyst"), "boussole", 2,
        "Sous le monde, un autre monde, où personne n'a jamais vu le ciel.|Un portail en pierre taillée, allumé avec le catalyseur.",
        "Beneath the world, another world, where no one has ever seen the sky.|A stone brick portal, lit with the catalyst.")
    c.a("ruche", "La Bumblezone", "The Bumblezone", M.t_dim("the_bumblezone:the_bumblezone", "minecraft:bee_nest"), "boussole", 1,
        "Une dimension entière de miel et d'abeilles. Bzzz.|Lance une perle de l'Ender dans un nid d'abeilles.",
        "A whole dimension of honey and bees. Bzzz.|Throw an ender pearl into a bee nest.")
    c.a("otherside", "L'Autre Côté", "The Otherside", M.t_dim("deeperdarker:otherside", "deeperdarker:heart_of_the_deep"), "nether", 2,
        "Derrière les cités antiques, le silence a un royaume.", "Behind the ancient cities, silence has a kingdom.")
    c.a("end", "L'End", "The End", M.t_dim("minecraft:the_end", "minecraft:ender_eye"), "nether", 2,
        "Le bout du monde. Il y a quelqu'un qui t'attend là-bas.", "The end of the world. Someone is waiting for you there.")
    c.a("voyageur", "Grand voyageur", "Great Traveller", M.t_check("J'ai tout vu", "I've seen it all"), ["crepuscule", "aether", "undergarden", "otherside", "end"], 3,
        "Tu as marché sous six ciels différents. Peu de gens peuvent en dire autant.", "You have walked under six different skies. Few can say the same.")
    c.a("orbite", "Au-delà du ciel", "Beyond the Sky", M.t_dim("ad_astra:moon", "ad_astra:moon_globe"), "voyageur", 3,
        "La lune elle-même. Le chapitre « Vers les étoiles » de la Voie du Soleil explique comment y aller.",
        "The moon itself. The \"To the Stars\" chapter on the Path of the Sun explains how to get there.", opt=True)
    return c


def nether(M):
    c = M.chap("nether", "equinoxe_mondes", "Le Nether", "The Nether", "minecraft:netherrack",
               "Lave, forteresses et bastions : survivre puis prospérer dans le monde de feu.",
               "Lava, fortresses and bastions: survive, then thrive in the world of fire.")
    c.sec("Survivre", "Survive")
    c.a("portail", "Un portail", "A Portal", ("minecraft:obsidian", 10), (), 1,
        "Dix blocs d'obsidienne et un briquet. Le Nether n'attend que toi.|NetherPortalFix : tu ressors toujours par le portail d'où tu es venu.",
        "Ten obsidian blocks and a flint and steel. The Nether is waiting.|NetherPortalFix: you always come back out through the portal you came from.")
    c.a("resistance", "Résister au feu", "Fire Resistance", "minecraft:magma_cream", "portail", 1,
        "Une potion de résistance au feu sauve plus de vies que n'importe quelle épée.", "A fire resistance potion saves more lives than any sword.")
    c.a("or_pigman", "Payer en or", "Paying in Gold", ("minecraft:gold_ingot", 8), "portail", 1,
        "Porte une pièce d'armure en or : les piglins te laisseront tranquille. Lance-leur un lingot pour troquer.",
        "Wear one piece of gold armor: piglins will leave you alone. Throw them an ingot to barter.")
    c.a("quartz", "Le quartz du Nether", "Nether Quartz", ("minecraft:quartz", 16), "portail", 1,
        "Blanc et brillant au milieu de la roche rouge.", "White and shiny amid the red rock.")
    c.a("champignons", "Les forêts du Nether", "Nether Forests", ["minecraft:crimson_fungus", "minecraft:warped_fungus"], "portail", 1,
        "Des champignons géants, rouges ou turquoise.", "Giant fungi, red or turquoise.")
    c.sec("Les forteresses", "Fortresses")
    c.a("forteresse", "La forteresse", "The Fortress", ("minecraft:nether_wart", 8), "resistance", 2,
        "YUNG's Better Nether Fortresses : de vraies citadelles, bien gardées.", "YUNG's Better Nether Fortresses: real citadels, well guarded.")
    c.a("blaze", "Les bâtons de blaze", "Blaze Rods", ("minecraft:blaze_rod", 6), "forteresse", 1,
        "Le feu fait créature. Ses bâtons alimentent l'alambic et l'œil de l'Ender.", "Fire made flesh. Its rods fuel the brewing stand and the eye of ender.")
    c.a("crane", "Un crâne de wither squelette", "A Wither Skeleton Skull", "minecraft:wither_skeleton_skull", "forteresse", 2,
        "Il en faudra trois. Pour une très mauvaise idée.", "You'll need three. For a very bad idea.")
    c.a("alambic", "L'alambic", "The Brewing Stand", "minecraft:brewing_stand", "blaze", 1,
        "Des potions pour tout : vitesse, force, vision nocturne...", "Potions for everything: speed, strength, night vision...")
    c.sec("Les bastions", "Bastions")
    c.a("bastion", "Un bastion", "A Bastion", "minecraft:gilded_blackstone", "or_pigman", 2,
        "La forteresse des piglins, pleine d'or et de dangers.", "The piglins' stronghold, full of gold and danger.")
    c.a("debris", "Les débris antiques", "Ancient Debris", ("minecraft:ancient_debris", 4), "bastion", 2,
        "Enfouis profondément, ils résistent même à la lave.", "Buried deep, they even resist lava.")
    c.a("netherite", "La netherite", "Netherite", "minecraft:netherite_ingot", "debris", 3,
        "Le métal le plus solide du monde. Ton équipement ne craint plus rien.", "The strongest metal in the world. Your gear fears nothing now.")
    c.a("gabarit", "Le gabarit d'amélioration", "The Upgrade Template", "minecraft:netherite_upgrade_smithing_template", "bastion", 1,
        "Trouvé dans les coffres des bastions, il sert à passer le diamant en netherite.", "Found in bastion chests, it turns diamond gear into netherite.")
    c.sec("Nourished Nether", "Nourished Nether")
    c.a("cendre", "La cendre", "Ash", ("nourished_nether:ash_lump", 8), "portail", 1,
        "Nourished Nether ajoute des déserts de cendres et des créatures étranges.", "Nourished Nether adds ash deserts and strange creatures.")
    c.a("necronium", "Le nécronium", "Necronium", ("nourished_nether:necronium_ingot", 4), "cendre", 2,
        "Un métal sombre forgé à partir des restes des morts.", "A dark metal forged from the remains of the dead.")
    c.a("forge_ames", "La forge des âmes", "The Soul Forge", "nourished_nether:soul_forge", "necronium", 1,
        "Un four qui brûle au charbon d'âme.", "A furnace that burns soul coal.")
    c.a("ectoplasme", "L'ectoplasme", "Ectoplasm", "nourished_nether:ectoplasm", "cendre", 1,
        "Laissé par les fantômes du Nether. Gluant et lumineux.", "Left by Nether ghosts. Sticky and glowing.", opt=True)
    c.a("hoglin", "Un rôti de hoglin", "Roast Hoglin", "nourished_nether:cooked_hoglin", "champignons", 1,
        "Le Nether a aussi sa cuisine.", "The Nether has a cuisine too.")
    c.a("maitre_nether", "Maître du Nether", "Master of the Nether", M.t_check("Le feu ne me fait plus peur", "Fire no longer scares me"),
        ["netherite", "alambic", "crane", "necronium"], 3,
        "Tu marches dans la lave comme d'autres dans la rosée du matin.", "You walk through lava like others walk through morning dew.")
    return c


def crepuscule(M):
    c = M.chap("crepuscule", "equinoxe_mondes", "La Forêt du Crépuscule", "The Twilight Forest", "twilightforest:twilight_portal_miniature_structure",
               "Une dimension de boss et de trésors, où chaque victoire ouvre la région suivante.",
               "A dimension of bosses and treasures, where each victory opens the next region.")
    c.sec("Premiers pas au crépuscule", "First Steps in the Twilight")
    c.a("luciole", "Une luciole en bocal", "A Firefly Jar", "twilightforest:firefly_jar", (), 1,
        "La première lumière du crépuscule. Attrape une luciole et mets-la dans un bocal.",
        "The first light of the twilight. Catch a firefly and put it in a jar.")
    c.a("carte_magique", "La carte magique", "The Magic Map", "twilightforest:magic_map", (), 1,
        "Elle montre les biomes et les grandes structures de la forêt.|Fabriquée avec un focus de carte magique (plume de corbeau, poudre lumineuse, racine).",
        "It shows the forest's biomes and major structures.|Made with a magic map focus (raven feather, glowstone dust, liveroot).")
    c.a("racine", "La racine vivante", "Liveroot", ("twilightforest:liveroot", 8), (), 1,
        "Des racines qui poussent dans les grottes et sous les arbres.", "Roots that grow in caves and under trees.")
    c.a("bois_fer", "Le bois de fer", "Ironwood", ("twilightforest:ironwood_ingot", 8), "racine", 1,
        "Racines, fer et or fondus ensemble : un métal qui ne craint pas l'eau.", "Roots, iron and gold melted together: a metal that doesn't mind water.")
    c.a("outils_bois_fer", "Les outils en bois de fer", "Ironwood Tools", "twilightforest:ironwood_pickaxe", "bois_fer", 1,
        "Enchantés dès leur fabrication.", "Enchanted as soon as they're made.")
    c.a("baies_torche", "Les baies-torches", "Torchberries", ("twilightforest:torchberries", 8), (), 1,
        "Des baies lumineuses qui pendent du plafond des grottes.", "Glowing berries hanging from cave ceilings.")
    c.a("table_desassemblage", "La table de désassemblage", "The Uncrafting Table", "twilightforest:uncrafting_table", "carte_magique", 2,
        "Elle défait les objets en leurs ingrédients. Et un objet enchanté peut y perdre ses enchantements... ou les garder.",
        "It takes items apart into their ingredients. An enchanted item may lose its enchantments there... or keep them.")
    c.sec("La Naga et la Liche", "The Naga and the Lich")
    c.a("ecaille", "Les écailles de Naga", "Naga Scales", ("twilightforest:naga_scale", 6), "carte_magique", 2,
        "La Naga garde la cour au centre de la forêt. Ses écailles font une armure solide.",
        "The Naga guards the courtyard at the heart of the forest. Its scales make sturdy armor.")
    c.a("armure_naga", "L'armure de Naga", "Naga Armor", ["twilightforest:naga_chestplate", "twilightforest:naga_leggings"], "ecaille", 1,
        "Elle protège du feu et des coups.", "It protects against fire and blows.")
    c.a("sceptre_vie", "Les sceptres de la Liche", "The Lich's Scepters", "twilightforest:lifedrain_scepter", "ecaille", 2,
        "Drain de vie, zombies, fortification : la Liche laisse des sceptres puissants.", "Life drain, zombies, fortification: the Lich leaves powerful scepters.")
    c.a("couronne", "Le trophée de la Liche", "The Lich Trophy", "twilightforest:lich_trophy", "sceptre_vie", 1,
        "À accrocher au-dessus de la cheminée.", "To hang above the fireplace.", opt=True)
    c.sec("Le marais et la neige", "Swamp and Snow")
    c.a("meef", "La viande de minotaure", "Meef", "twilightforest:cooked_meef", "sceptre_vie", 1,
        "Le labyrinthe est plein de minotaures. Ils ont bon goût.", "The labyrinth is full of minotaurs. They taste good.")
    c.a("pioche_labyrinthe", "La pioche brise-labyrinthe", "The Mazebreaker Pickaxe", "twilightforest:mazebreaker_pickaxe", "meef", 2,
        "Le Minoshroom la laisse en partant. Elle creuse la pierre du labyrinthe comme du beurre.",
        "The Minoshroom leaves it behind. It digs through maze stone like butter.")
    c.a("sang_feu", "Le sang de feu", "Fiery Blood", "twilightforest:fiery_blood", "pioche_labyrinthe", 2,
        "L'Hydre règne sur le marais de feu. Son sang bout encore.", "The Hydra rules the fire swamp. Its blood still boils.")
    c.a("lingot_feu", "Le lingot de feu", "The Fiery Ingot", ("twilightforest:fiery_ingot", 2), "sang_feu", 2,
        "Fer et sang de feu : un métal qui brûle ceux qu'il touche.", "Iron and fiery blood: a metal that burns whatever it touches.")
    c.a("armure_feu", "L'armure de feu", "Fiery Armor", "twilightforest:fiery_chestplate", "lingot_feu", 3,
        "Celui qui la porte n'a plus jamais froid. Ni peur.", "Whoever wears it is never cold again. Nor afraid.")
    c.a("fourrure", "La fourrure arctique", "Arctic Fur", ("twilightforest:arctic_fur", 4), "sceptre_vie", 1,
        "Les yétis de la neige portent une fourrure épaisse.", "The snow yetis wear thick fur.")
    c.a("armure_arctique", "L'armure arctique", "Arctic Armor", "twilightforest:arctic_chestplate", "fourrure", 1,
        "Teinte-la comme du cuir, et ne crains plus le froid.", "Dye it like leather and never fear the cold.")
    c.a("fourrure_alpha", "La fourrure du Yéti Alpha", "Alpha Yeti Fur", "twilightforest:alpha_yeti_fur", "fourrure", 2,
        "Le grand Yéti des grottes de glace. Il lance des blocs de glace.", "The great Yeti of the ice caves. It hurls blocks of ice.")
    c.a("bombe_glace", "La bombe de glace", "The Ice Bomb", [M.kill("twilightforest:snow_queen", 1, "twilightforest:ice_bomb"), "twilightforest:ice_bomb"], "fourrure_alpha", 3,
        "La Reine des neiges ne cède jamais facilement.", "The Snow Queen never gives in easily.")
    c.sec("Les hautes terres", "The Highlands")
    c.a("feuille_acier", "La feuille d'acier", "Steeleaf", ("twilightforest:steeleaf_ingot", 8), "racine", 1,
        "Des feuilles aussi dures que l'acier. Avec elles, des outils et une armure.", "Leaves as hard as steel. They make tools and armor.")
    c.a("metal_chevalier", "Le métal des chevaliers", "Knightmetal", ("twilightforest:knightmetal_ingot", 8), "lingot_feu", 2,
        "Des chevaliers fantômes gardent le tombeau. Leur armure se fond en lingots.", "Phantom knights guard the tomb. Their armor melts into ingots.")
    c.a("carminite", "La carminite", "Carminite", ("twilightforest:carminite", 4), "metal_chevalier", 1,
        "Les tours sombres en sont pleines, gardées par des créatures de carminite.|Elles ne s'ouvrent qu'une fois les chevaliers fantômes vaincus.",
        "The dark towers are full of it, guarded by carminite creatures.|They only open once the Knight Phantoms are defeated.")
    c.a("larmes_feu", "Les larmes de feu", "Fiery Tears", "twilightforest:fiery_tears", "carminite", 2,
        "L'Ur-Ghast pleure des larmes brûlantes au sommet de sa tour.", "The Ur-Ghast weeps burning tears at the top of its tower.")
    c.a("bloc_chaine", "Le bloc et chaîne", "The Block and Chain", "twilightforest:block_and_chain", "metal_chevalier", 1,
        "Une arme brutale qui brise même les blocs.", "A brutal weapon that even breaks blocks.")
    c.a("trophee_hydre", "Le trophée de l'Hydre", "The Hydra Trophy", "twilightforest:hydra_trophy", "sang_feu", 1,
        "Trois têtes, une seule place sur le mur.", "Three heads, one spot on the wall.", opt=True)
    c.a("forteresse_finale", "Le maître du crépuscule", "Master of the Twilight", M.t_check("J'ai libéré la forêt", "I freed the forest"),
        ["armure_feu", "bombe_glace", "larmes_feu", "bloc_chaine", "feuille_acier"], 4,
        "La forêt respire enfin. Le crépuscule est devenu une aube.", "The forest breathes at last. The twilight has become a dawn.")
    return c


def aether(M):
    c = M.chap("aether", "equinoxe_mondes", "L'Aether", "The Aether", "aether:aether_portal_frame",
               "The Aether, Deep Aether et Lost Content : des îles dans le ciel, des donjons et des trésors divins.",
               "The Aether, Deep Aether and Lost Content: islands in the sky, dungeons and divine treasures.")
    c.sec("Les îles flottantes", "The Floating Islands")
    c.a("bois_ciel", "Le bois de ciel", "Skyroot", ("aether:skyroot_planks", 16), (), 1,
        "Le bois des îles flottantes. Les outils en bois de ciel doublent les récoltes.", "The wood of the floating islands. Skyroot tools double drops.")
    c.a("pierre_sainte", "La pierre sacrée", "Holystone", ("aether:holystone", 32), "bois_ciel", 1,
        "La roche de l'Aether. Les outils en pierre sacrée font parfois tomber de l'ambrosium.", "The Aether's rock. Holystone tools sometimes drop ambrosium.")
    c.a("ambrosium", "Les éclats d'ambrosium", "Ambrosium Shards", ("aether:ambrosium_shard", 8), "pierre_sainte", 1,
        "Ils soignent un peu, et alimentent l'autel et le congélateur.", "They heal a little, and fuel the altar and the freezer.")
    c.a("seau_bois", "Le seau en bois de ciel", "The Skyroot Bucket", "aether:skyroot_bucket", "bois_ciel", 1,
        "Le fer est rare là-haut. Ce seau-là fait l'affaire.", "Iron is rare up there. This bucket does the job.")
    c.a("autel", "L'autel", "The Altar", "aether:altar", "ambrosium", 1,
        "Il enchante les objets de l'Aether, et répare l'équipement abîmé.", "It enchants Aether items and repairs damaged gear.")
    c.a("congelateur", "Le congélateur", "The Freezer", "aether:freezer", "ambrosium", 1,
        "Il gèle l'eau, la lave... et quelques objets spéciaux.", "It freezes water, lava... and a few special items.")
    c.a("zanite", "Les gemmes de zanite", "Zanite Gemstones", ("aether:zanite_gemstone", 8), "pierre_sainte", 1,
        "Des outils en zanite deviennent plus efficaces à mesure qu'ils s'usent.", "Zanite tools get more efficient as they wear down.")
    c.a("nuage_or", "Le nuage doré", "The Golden Aercloud", ("aether:golden_aercloud", 4), "bois_ciel", 1,
        "On peut marcher dessus, et il amortit les chutes.", "You can walk on it, and it breaks your fall.")
    c.a("parachute", "Le parachute", "The Parachute", "aether:cold_parachute", "nuage_or", 1,
        "Pour les sauts imprévus au-dessus du vide.", "For unplanned jumps over the void.")
    c.a("moa", "Un œuf de moa", "A Moa Egg", M.t_check("J'ai fait éclore un moa", "I hatched a moa"), "autel", 1,
        "Les moas sont de grands oiseaux que l'on peut monter. Ils sautent très haut.", "Moas are big birds you can ride. They jump very high.", opt=True)
    c.sec("Les donjons", "Dungeons")
    c.a("cle_bronze", "La clé de bronze", "The Bronze Key", "aether:bronze_dungeon_key", "zanite", 2,
        "Le Slider garde le donjon de bronze. C'est un bloc de pierre géant qui glisse vers toi.",
        "The Slider guards the bronze dungeon. It's a giant stone block that slides towards you.")
    c.a("cle_argent", "La clé d'argent", "The Silver Key", "aether:silver_dungeon_key", "cle_bronze", 2,
        "La Reine des Valkyries attend dans son temple d'argent.", "The Valkyrie Queen waits in her silver temple.")
    c.a("cle_or", "La clé d'or", "The Gold Key", "aether:gold_dungeon_key", "cle_argent", 3,
        "L'Esprit du Soleil règne sur le donjon d'or. Plus près du soleil, impossible.", "The Sun Spirit rules the gold dungeon. You can't get closer to the sun.")
    c.a("gravitite", "La gravitite enchantée", "Enchanted Gravitite", ("aether:enchanted_gravitite", 4), "cle_argent", 2,
        "Une pierre qui tombe vers le haut. Enchantée à l'autel, elle donne un équipement léger.",
        "A stone that falls upwards. Enchanted at the altar, it makes light gear.")
    c.a("armure_gravitite", "L'armure de gravitite", "Gravitite Armor", ["aether:gravitite_chestplate", "aether:gravitite_boots"], "gravitite", 2,
        "Sauter plus haut que jamais.", "Jump higher than ever.")
    c.a("armure_phenix", "L'armure du phénix", "Phoenix Armor", "aether:phoenix_chestplate", "cle_or", 3,
        "Elle te protège du feu et de la lave, et devient obsidienne au contact de l'eau.", "It protects you from fire and lava, and turns to obsidian on contact with water.")
    c.a("gants", "Des gants", "Gloves", "aether:iron_gloves", "zanite", 1,
        "Les accessoires de l'Aether se portent dans des emplacements à part.", "Aether accessories go in their own slots.")
    c.a("cape", "La cape d'agilité", "The Agility Cape", "aether:agility_cape", "gants", 1,
        "Monter les blocs sans sauter.", "Step up blocks without jumping.", opt=True)
    c.sec("Deep Aether", "Deep Aether")
    c.a("skyjade", "Le jade céleste", "Skyjade", ("deep_aether:skyjade", 8), "pierre_sainte", 1,
        "Deep Aether ajoute de nouveaux biomes et minerais. Le skyjade fait de bons outils.", "Deep Aether adds new biomes and ores. Skyjade makes good tools.")
    c.a("oratie", "Le lingot de stratus", "Stratus Ingot", ("deep_aether:stratus_ingot", 4), "skyjade", 1,
        "Un métal léger forgé avec les nuages des îles.", "A light metal forged with the islands' clouds.")
    c.a("cle_laiton", "La clé de laiton", "The Brass Key", "deep_aether:brass_dungeon_key", "oratie", 2,
        "Un donjon de laiton, et un gardien des tempêtes.", "A brass dungeon, and a guardian of storms.")
    c.a("tempete", "L'épée des tempêtes", "The Storm Sword", "deep_aether:storm_sword", "cle_laiton", 2,
        "Un éclair dans une lame.", "A lightning bolt in a blade.")
    c.a("caille", "La caille de l'Aether", "Aether Quail", "deep_aether:cooked_quail", "skyjade", 1,
        "Un petit oiseau des prairies célestes.", "A little bird of the sky meadows.", opt=True)
    c.sec("Lost Content", "Lost Content")
    c.a("bouclier_zanite", "Le bouclier de zanite", "The Zanite Shield", "lost_aether_content:zanite_shield", "zanite", 1,
        "Lost Content ramène des objets oubliés des anciennes versions de l'Aether.", "Lost Content brings back forgotten items from old Aether versions.")
    c.a("cle_platine", "La clé de platine", "The Platinum Key", "lost_aether_content:platinum_key", "cle_or", 3,
        "Un dernier donjon, pour les plus courageux.", "One last dungeon, for the bravest.")
    c.a("maitre_ciel", "Maître du ciel", "Master of the Sky", M.t_check("J'ai conquis l'Aether", "I conquered the Aether"),
        ["armure_phenix", "armure_gravitite", "tempete", "cle_platine"], 4,
        "Au-dessus des nuages, plus près du soleil que quiconque. La Voie du Soleil n'a jamais si bien porté son nom.",
        "Above the clouds, closer to the sun than anyone. The Path of the Sun has never been more fitting.")
    return c


def undergarden(M):
    c = M.chap("undergarden", "equinoxe_mondes", "L'Undergarden", "The Undergarden", "undergarden:catalyst",
               "Sous le monde, une caverne immense et ses métaux oubliés.", "Below the world, an immense cavern and its forgotten metals.")
    c.sec("La descente", "The Descent")
    c.a("catalyseur", "Le catalyseur", "The Catalyst", "undergarden:catalyst", (), 1,
        "Fer et or autour d'une perle : la clé de l'Undergarden.|Construis un cadre en pierre taillée et allume-le avec le catalyseur.",
        "Iron and gold around a pearl: the key to the Undergarden.|Build a stone brick frame and light it with the catalyst.")
    c.a("pierre_profonde", "La roche des profondeurs", "Depthrock", ("undergarden:depthrock", 32), "catalyseur", 1,
        "La pierre grise de l'Undergarden.", "The Undergarden's grey stone.")
    c.a("champignons", "Les champignons géants", "Giant Mushrooms", ["undergarden:indigo_mushroom", "undergarden:blood_mushroom", "undergarden:ink_mushroom"], "catalyseur", 1,
        "Ici, les arbres sont des champignons.", "Here, the trees are mushrooms.")
    c.a("baies", "Les baies ampoules", "Blisterberries", ("undergarden:blisterberry", 8), "catalyseur", 1,
        "Ne les mange pas crues. Lance-les avec une fronde.", "Don't eat them raw. Throw them with a slingshot.")
    c.a("fronde", "La fronde", "The Slingshot", "undergarden:slingshot", "baies", 1,
        "Une arme simple pour un monde sans flèches.", "A simple weapon for a world without arrows.")
    c.a("courge", "La gloomgourde", "The Gloomgourd", "undergarden:gloomgourd", "champignons", 1,
        "Une citrouille des ténèbres. Elle fait une bonne tarte.", "A pumpkin of the dark. It makes a good pie.")
    c.a("tarte", "La tarte gloomgourde", "Gloomgourd Pie", "undergarden:gloomgourd_pie", "courge", 1,
        "Sombre mais sucrée.", "Dark but sweet.", opt=True)
    c.sec("Les métaux oubliés", "Forgotten Metals")
    c.a("cloggrum", "Le cloggrum", "Cloggrum", ("undergarden:cloggrum_ingot", 8), "pierre_profonde", 1,
        "Un métal lourd et terne, très répandu.", "A heavy, dull metal, very common.")
    c.a("armure_cloggrum", "L'armure de cloggrum", "Cloggrum Armor", "undergarden:cloggrum_chestplate", "cloggrum", 1,
        "Solide comme le fer, en plus massif.", "As tough as iron, but bulkier.")
    c.a("bouclier", "Le bouclier de cloggrum", "The Cloggrum Shield", "undergarden:cloggrum_shield", "cloggrum", 1,
        "Pour encaisser les charges des brutes.", "To absorb the brutes' charges.")
    c.a("froststeel", "L'acier de givre", "Froststeel", ("undergarden:froststeel_ingot", 8), "cloggrum", 2,
        "Il gèle et ralentit ceux qu'il frappe.", "It freezes and slows whatever it strikes.")
    c.a("utheric", "Le cristal d'uthérium", "Utherium", ("undergarden:utherium_crystal", 8), "cloggrum", 2,
        "Un cristal rouge, mortel pour les créatures corrompues.", "A red crystal, deadly to corrupted creatures.")
    c.a("regalium", "Le régalium", "Regalium", ("undergarden:regalium_crystal", 4), "cloggrum", 1,
        "Un cristal doré, précieux et rare.", "A golden crystal, precious and rare.")
    c.a("oublie", "Le métal oublié", "Forgotten Metal", ("undergarden:forgotten_ingot", 2), ["froststeel", "utheric"], 3,
        "Seuls les gardiens oubliés en portent. Il est terrible contre les monstres de l'Undergarden.",
        "Only the forgotten guardians carry it. It's devastating against Undergarden monsters.")
    c.a("hache_oubliee", "La hache de bataille oubliée", "The Forgotten Battleaxe", "undergarden:forgotten_battleaxe", "oublie", 2,
        "Une arme d'un autre âge.", "A weapon from another age.")
    c.a("masticateur", "Les écailles du masticateur", "Masticator Scales", "undergarden:masticator_scales", "armure_cloggrum", 2,
        "Le masticateur mange tout. Même les aventuriers imprudents.", "The masticator eats everything. Even careless adventurers.")
    c.a("maitre_profondeurs", "Celui qui n'a pas besoin du ciel", "One Who Needs No Sky", M.t_check("Je connais l'Undergarden", "I know the Undergarden"),
        ["hache_oubliee", "masticateur", "regalium", "fronde"], 3,
        "Tu as appris à vivre sans soleil ni lune. Et pourtant, tu remontes toujours les voir.",
        "You learned to live without sun or moon. And yet, you always go back up to see them.")
    return c


def bumblezone(M):
    c = M.chap("bumblezone", "equinoxe_mondes", "La Bumblezone", "The Bumblezone", "the_bumblezone:honey_crystal",
               "Une dimension de ruches géantes, de miel et de cristaux.", "A dimension of giant hives, honey and crystals.", True)
    c.sec("Bienvenue dans la ruche", "Welcome to the Hive")
    c.a("miel_pur", "Le cristal de miel", "Honey Crystal", ("the_bumblezone:honey_crystal_shards", 8), (), 1,
        "Le miel durci en cristaux dorés.|Pour entrer, lance une perle de l'Ender dans un nid d'abeilles. Pour sortir, tombe sous le fond.",
        "Honey hardened into golden crystals.|To get in, throw an ender pearl into a bee nest. To leave, fall below the bottom.")
    c.a("cire", "La cire d'abeille", "Beeswax", ("the_bumblezone:beehive_beeswax", 8), "miel_pur", 1,
        "Les murs de la ruche, morceau par morceau.", "The hive walls, piece by piece.")
    c.a("pollen", "Une boule de pollen", "A Pollen Puff", ("the_bumblezone:pollen_puff", 8), "miel_pur", 1,
        "Lance-la sur une fleur pour la faire pousser, ou sur une abeille pour la calmer.", "Throw it at a flower to make it grow, or at a bee to calm it.")
    c.a("pain_abeille", "Le pain d'abeille", "Bee Bread", "the_bumblezone:bee_bread", "pollen", 1,
        "Le repas des abeilles. Il soigne et rend les abeilles amicales.", "The bees' meal. It heals and makes bees friendly.")
    c.a("soupe", "La soupe d'abeille", "Bee Soup", "the_bumblezone:bee_soup", "pain_abeille", 1,
        "Une soupe sucrée et réconfortante.", "A sweet, comforting soup.", opt=True)
    c.a("sceau", "Un seau de miel", "A Honey Bucket", "the_bumblezone:honey_bucket", "miel_pur", 1,
        "Le miel coule en rivières ici.", "Honey flows in rivers here.")
    c.sec("L'équipement des abeilles", "Bee Gear")
    c.a("dard", "Le dard", "The Stinger", ("the_bumblezone:bee_stinger", 4), "cire", 1,
        "Arraché à une abeille fâchée. Prudence.", "Taken from an angry bee. Careful.")
    c.a("lance", "La lance à dard", "The Stinger Spear", "the_bumblezone:stinger_spear", "dard", 1,
        "Une lance qui empoisonne.", "A spear that poisons.")
    c.a("plastron", "Le plastron d'abeille", "The Bumble Bee Chestplate", "the_bumblezone:bumble_bee_chestplate_1", "dard", 2,
        "Il permet de voler un peu, comme une abeille.", "It lets you fly a little, like a bee.")
    c.a("bottes", "Les bottes d'abeille charpentière", "Carpenter Bee Boots", "the_bumblezone:carpenter_bee_boots_1", "dard", 2,
        "Grimpe aux murs et creuse plus vite.", "Climb walls and dig faster.")
    c.a("jambieres", "Les jambières d'abeille", "Honey Bee Leggings", "the_bumblezone:honey_bee_leggings_1", "dard", 2,
        "Elles récoltent le pollen des fleurs quand tu passes.", "They collect pollen from flowers as you pass.")
    c.a("canon", "Le canon à abeilles", "The Bee Cannon", "the_bumblezone:bee_cannon", "lance", 2,
        "Il tire des abeilles. Oui, vraiment.", "It fires bees. Yes, really.")
    c.a("boussole_miel", "La boussole à miel", "The Honey Compass", "the_bumblezone:honey_compass", "cire", 1,
        "Elle mène aux structures de la Bumblezone.", "It leads to Bumblezone structures.")
    c.sec("La reine", "The Queen")
    c.a("gelee_royale", "La gelée royale", "Royal Jelly", "the_bumblezone:royal_jelly_bottle", "pain_abeille", 2,
        "La nourriture des reines. Rare et précieuse.", "The food of queens. Rare and precious.")
    c.a("essence", "L'essence des abeilles", "Essence of the Bees", "the_bumblezone:essence_of_the_bees", "gelee_royale", 3,
        "La reine des abeilles offre cette essence à ceux qui l'ont aidée. Elle rend les abeilles amicales pour toujours.",
        "The Bee Queen grants this essence to those who helped her. It makes bees friendly forever.")
    c.a("ami_abeilles", "L'ami des abeilles", "Friend of the Bees", M.t_check("Les abeilles m'adorent", "The bees love me"),
        ["essence", "plastron", "canon", "boussole_miel"], 3,
        "Bzzz. Ça veut dire merci, en abeille.", "Bzzz. That means thank you, in bee.")
    return c


def alexscaves(M):
    c = M.chap("alexscaves", "equinoxe_mondes", "Les grottes d'Alex", "Alex's Caves", "alexscaves:cave_codex",
               "Cinq grands biomes souterrains : magnétique, primordial, toxique, abyssal et des ténèbres. Et un sixième, tout en sucre.",
               "Five great underground biomes: magnetic, primordial, toxic, abyssal and dark. And a sixth, made of sugar.")
    c.sec("Trouver les grottes", "Finding the Caves")
    c.a("carte", "La carte des grottes", "The Cave Map", "alexscaves:cave_map", (), 1,
        "Les cartographes et les tablettes de grotte indiquent où se cache chaque biome.|Une tablette de grotte se change en carte chez un cartographe.",
        "Cartographers and cave tablets show where each biome hides.|A cave tablet can be turned into a map by a cartographer.")
    c.a("codex", "Le codex des grottes", "The Cave Codex", "alexscaves:cave_codex", (), 1,
        "Le livre qui explique tout le mod. Lis-le.", "The book that explains the whole mod. Read it.")
    c.a("tablette", "Une tablette de grotte", "A Cave Tablet", "alexscaves:cave_tablet", "carte", 1,
        "On les trouve dans les coffres des structures souterraines.", "Found in the chests of underground structures.")
    c.sec("Les grottes magnétiques", "The Magnetic Caves")
    c.a("neodyme", "Le néodyme écarlate", "Scarlet Neodymium", ("alexscaves:scarlet_neodymium_ingot", 4), "tablette", 1,
        "Les aimants rouges attirent, les bleus repoussent.", "Red magnets attract, blue ones repel.")
    c.a("neodyme_azur", "Le néodyme azur", "Azure Neodymium", ("alexscaves:azure_neodymium_ingot", 4), "neodyme", 1,
        "Bleu comme la Voie de la Lune.", "Blue as the Path of the Moon.")
    c.a("gant", "Le gant galvanique", "The Galena Gauntlet", "alexscaves:galena_gauntlet", "neodyme", 2,
        "Attire et projette les objets en métal.", "Pulls and hurls metal objects.")
    c.a("ferrourite", "La bobine Tesla", "The Tesla Bulb", "alexscaves:tesla_bulb", "neodyme_azur", 1,
        "De l'électricité qui saute d'un bloc à l'autre.", "Electricity jumping from block to block.", opt=True)
    c.sec("Les grottes primordiales", "The Primordial Caves")
    c.a("ambre", "L'ambre", "Amber", ("alexscaves:amber", 8), "tablette", 1,
        "De la résine fossilisée. Parfois, un insecte y dort depuis des millions d'années.", "Fossilised resin. Sometimes an insect has slept in it for millions of years.")
    c.a("viande_dino", "La viande de dinosaure", "Dinosaur Chop", "alexscaves:cooked_dinosaur_chop", "ambre", 1,
        "Un repas préhistorique pour toute l'équipe.", "A prehistoric meal for the whole team.")
    c.a("pepite_dino", "Des pépites de dinosaure", "Dinosaur Nuggets", ("alexscaves:dinosaur_nugget", 4), "viande_dino", 1,
        "En forme de dinosaure, évidemment.", "Dinosaur-shaped, of course.", opt=True)
    c.a("os_primordial", "Les os primordiaux", "Primordial Bones", ("alexscaves:heavy_bone", 2), "ambre", 1,
        "Des os massifs, plus lourds que la pierre.", "Massive bones, heavier than stone.")
    c.a("tremblement", "Apprivoiser un dinosaure", "Taming a Dinosaur", M.t_check("J'ai un dinosaure", "I have a dinosaur"), "viande_dino", 2,
        "Certains dinosaures peuvent devenir tes amis. Le codex explique comment.", "Some dinosaurs can become your friends. The codex explains how.")
    c.sec("Les grottes toxiques", "The Toxic Caves")
    c.a("uranium", "L'uranium", "Uranium", ("alexscaves:uranium", 4), "tablette", 1,
        "Radioactif. Ne reste pas trop longtemps près des barils verts.", "Radioactive. Don't stay too long near the green barrels.")
    c.a("combinaison", "La combinaison anti-radiation", "The Hazmat Suit", ["alexscaves:hazmat_mask", "alexscaves:hazmat_chestplate"], "uranium", 2,
        "Pour survivre au milieu des déchets toxiques.", "To survive among the toxic waste.")
    c.a("fusil_rayon", "Le pistolet à rayons", "The Raygun", "alexscaves:raygun", "combinaison", 3,
        "Un rayon d'uranium qui fait fondre les monstres.", "An uranium ray that melts monsters.")
    c.sec("Les abysses", "The Abyss")
    c.a("scaphandre", "Le scaphandre", "The Diving Suit", ["alexscaves:diving_helmet", "alexscaves:diving_chestplate"], "tablette", 2,
        "Pour descendre au fond de l'abysse sans manquer d'air.", "To reach the bottom of the abyss without running out of air.")
    c.a("sous_marin", "Le sous-marin", "The Submarine", "alexscaves:submarine", "scaphandre", 3,
        "Explorer les profondeurs à l'abri, avec des phares.", "Explore the depths in safety, with headlights.")
    c.a("sushi", "Un sushi des abysses", "A Deep Sea Sushi Roll", "alexscaves:deep_sea_sushi_roll", "scaphandre", 1,
        "Fait avec des poissons qui n'ont jamais vu la lumière.", "Made with fish that have never seen light.", opt=True)
    c.sec("Les terres oubliées", "The Forlorn Hollows")
    c.a("galene", "La galène", "Galena", ("alexscaves:galena", 16), "tablette", 1,
        "La roche sombre des cavernes abandonnées.", "The dark rock of the forlorn caverns.")
    c.a("lambeaux", "Les lambeaux sombres", "Dark Tatters", ("alexscaves:dark_tatters", 4), "galene", 1,
        "Arrachés aux créatures qui rôdent dans le noir.", "Torn from the creatures that prowl in the dark.")
    c.a("cape_ombre", "La cape des ténèbres", "The Cloak of Darkness", "alexscaves:cloak_of_darkness", "lambeaux", 2,
        "Devenir invisible dans l'ombre.", "Become invisible in the shadows.")
    c.a("arc_effroi", "L'arc de l'effroi", "The Dreadbow", "alexscaves:dreadbow", "lambeaux", 2,
        "Ses flèches portent les ténèbres.", "Its arrows carry the darkness.")
    c.sec("La caverne sucrée", "The Candy Cavity")
    c.a("chocolat", "Le chocolat", "Chocolate", ("alexscaves:block_of_chocolate", 4), "tablette", 1,
        "Une grotte entière de chocolat et de caramel. Les dents des explorateurs n'y survivent pas.",
        "A whole cave of chocolate and caramel. Explorers' teeth don't survive it.")
    c.a("caramel", "Le caramel", "Caramel", ("alexscaves:caramel", 4), "chocolat", 1,
        "Collant, doré, irrésistible.", "Sticky, golden, irresistible.")
    c.a("four_confiserie", "Le four à confiseries", "The Confection Oven", "alexscaves:confection_oven", "caramel", 1,
        "Pour cuire des gâteaux de la taille d'une maison.", "To bake cakes the size of a house.", opt=True)
    c.a("speleologue", "Grand spéléologue", "Master Spelunker", M.t_check("J'ai vu toutes les grottes", "I've seen every cave"),
        ["gant", "tremblement", "fusil_rayon", "sous_marin", "cape_ombre", "caramel"], 4,
        "Six mondes sous tes pieds, et tu les connais tous.", "Six worlds beneath your feet, and you know them all.")
    return c


def profondeurs(M):
    c = M.chap("profondeurs", "equinoxe_mondes", "Le silence profond", "The Deep Silence", "deeperdarker:heart_of_the_deep",
               "Deeper and Darker : les cités antiques, le Warden et l'Autre Côté.", "Deeper and Darker: ancient cities, the Warden and the Otherside.", True)
    c.sec("Les cités antiques", "The Ancient Cities")
    c.a("sculk", "Le sculk", "Sculk", ("minecraft:sculk", 16), (), 1,
        "Il recouvre le fond du monde et entend chacun de tes pas.|Accroupis-toi pour marcher sans bruit. Ne réveille pas le Warden.",
        "It covers the bottom of the world and hears every step.|Sneak to walk silently. Don't wake the Warden.")
    c.a("eclat_echo", "Les éclats d'écho", "Echo Shards", ("minecraft:echo_shard", 4), "sculk", 1,
        "Trouvés dans les coffres des cités antiques.", "Found in ancient city chests.")
    c.a("boussole_retour", "La boussole de récupération", "The Recovery Compass", "minecraft:recovery_compass", "eclat_echo", 1,
        "Elle pointe vers l'endroit de ta dernière mort.", "It points to where you last died.")
    c.a("vase", "Un vase ancien", "An Ancient Vase", "deeperdarker:ancient_vase", "sculk", 1,
        "Casse-le : trésor ou mauvaise surprise.", "Break it: treasure or nasty surprise.")
    c.a("os_sculk", "L'os de sculk", "A Sculk Bone", "deeperdarker:sculk_bone", "sculk", 1,
        "Laissé par les squelettes de sculk.", "Dropped by sculk skeletons.")
    c.a("transmetteur", "Le transmetteur de sculk", "The Sculk Transmitter", "deeperdarker:sculk_transmitter", "os_sculk", 1,
        "Ouvre un coffre à distance, grâce aux vibrations.", "Opens a chest from afar, using vibrations.", opt=True)
    c.sec("L'Autre Côté", "The Otherside")
    c.a("coeur", "Le cœur des profondeurs", "The Heart of the Deep", "deeperdarker:heart_of_the_deep", "eclat_echo", 2,
        "Le Warden le porte. Il ouvre le portail des cités antiques vers l'Autre Côté.",
        "The Warden carries it. It opens the ancient city portal to the Otherside.")
    c.a("ardoise", "L'ardoise sombre", "Gloomslate", ("deeperdarker:gloomslate", 16), "coeur", 1,
        "La pierre de l'Autre Côté.", "The stone of the Otherside.")
    c.a("resonarium", "Le résonarium", "Resonarium", ("deeperdarker:resonarium", 4), "ardoise", 1,
        "Un minerai qui vibre doucement.", "An ore that hums softly.")
    c.a("plaque", "La plaque de résonarium", "The Resonarium Plate", "deeperdarker:resonarium_plate", "resonarium", 1,
        "La base de l'équipement de résonarium.", "The base of resonarium gear.")
    c.a("baton", "Le bâton sonore", "The Sonorous Staff", "deeperdarker:sonorous_staff", "plaque", 2,
        "Un rayon sonique, comme celui du Warden.", "A sonic beam, like the Warden's.")
    c.a("ame", "Le cristal d'âme", "The Soul Crystal", "deeperdarker:soul_crystal", "ardoise", 1,
        "Un cristal où dort une âme.", "A crystal where a soul sleeps.")
    c.a("elytres", "Les élytres d'âme", "Soul Elytra", "deeperdarker:soul_elytra", "ame", 3,
        "Des ailes qui se rechargent toutes seules.", "Wings that recharge by themselves.")
    c.sec("Le gardien", "The Guardian")
    c.a("gabarit", "Le gabarit du Warden", "The Warden Template", "deeperdarker:warden_upgrade_smithing_template", "coeur", 2,
        "Il transforme la netherite en équipement de Warden.", "It turns netherite into Warden gear.")
    c.a("carapace", "La carapace du Warden", "The Warden Carapace", "deeperdarker:warden_carapace", "gabarit", 2,
        "Plus dure que la netherite.", "Harder than netherite.")
    c.a("armure_warden", "L'armure du Warden", "Warden Armor", ["deeperdarker:warden_helmet", "deeperdarker:warden_chestplate"], "carapace", 3,
        "Le silence fait armure.", "Silence made armor.")
    c.a("maitre_silence", "Maître du silence", "Master of Silence", M.t_check("Je marche sans bruit", "I walk without a sound"),
        ["elytres", "armure_warden", "baton"], 3,
        "Le Warden ne t'entend plus. Personne ne t'entend plus.", "The Warden no longer hears you. No one does.")
    return c


def fin(M):
    c = M.chap("fin", "equinoxe_mondes", "L'End", "The End", "minecraft:end_stone",
               "Le dragon, les cités de l'End, et les îles transformées par Endergetic et Enlightend.",
               "The dragon, the End cities, and the islands reshaped by Endergetic and Enlightend.")
    c.sec("Vers l'End", "To the End")
    c.a("yeux", "Les yeux de l'Ender", "Eyes of Ender", ("minecraft:ender_eye", 12), (), 1,
        "Douze yeux pour réveiller le portail.", "Twelve eyes to awaken the portal.")
    c.a("pierre_end", "La pierre de l'End", "End Stone", ("minecraft:end_stone", 32), "yeux", 1,
        "Le sol pâle des îles de l'End.", "The pale ground of the End islands.")
    c.a("oeuf", "L'œuf du dragon", "The Dragon Egg", "minecraft:dragon_egg", "pierre_end", 3,
        "Le dragon est tombé. Son œuf est à toi, si tu sais l'attraper.|Pousse-le avec un piston, ou casse le bloc en dessous avec une torche prête à le recevoir.",
        "The dragon has fallen. Its egg is yours, if you can catch it.|Push it with a piston, or break the block beneath with a torch ready to catch it.")
    c.a("souffle", "Le souffle du dragon", "Dragon's Breath", ("minecraft:dragon_breath", 4), "oeuf", 1,
        "Une fiole tendue vers le souffle violet du dragon.", "A bottle held up to the dragon's purple breath.", opt=True)
    c.sec("Les cités de l'End", "The End Cities")
    c.a("passerelle", "La passerelle", "The Gateway", "minecraft:ender_pearl", "oeuf", 1,
        "Lance une perle dans la passerelle pour rejoindre les îles lointaines.", "Throw a pearl into the gateway to reach the outer islands.")
    c.a("chorus", "Le fruit chorus", "Chorus Fruit", ("minecraft:chorus_fruit", 16), "passerelle", 1,
        "Il te téléporte un peu au hasard. Amusant, parfois.", "It teleports you somewhat at random. Fun, sometimes.")
    c.a("shulker", "Les carapaces de shulker", "Shulker Shells", ("minecraft:shulker_shell", 4), "passerelle", 2,
        "Les cités de l'End en sont gardées. Leurs carapaces font des boîtes qui gardent leur contenu.",
        "The End cities are guarded by them. Their shells make boxes that keep their contents.")
    c.a("elytres", "Les élytres", "Elytra", "minecraft:elytra", "shulker", 3,
        "Sur la proue des navires de l'End, des ailes attendent un pilote.", "On the prow of End ships, wings await a pilot.")
    c.a("fusees", "Des fusées de feu d'artifice", "Firework Rockets", ("minecraft:firework_rocket", 32), "elytres", 1,
        "Le moteur des élytres.", "The elytra's engine.")
    c.sec("Endergetic Expansion", "Endergetic Expansion")
    c.a("corrock", "Le corrock", "Corrock", ("endergetic:end_corrock", 8), "pierre_end", 1,
        "Un corail de l'End qui change selon la dimension où il pousse.", "An End coral that changes with the dimension it grows in.")
    c.a("bolloom", "Le fruit bolloom", "Bolloom Fruit", "endergetic:bolloom_fruit", "corrock", 1,
        "Accroche un ballon bolloom à une barrière... ou à un animal.", "Tie a bolloom balloon to a fence... or an animal.")
    c.a("booflo", "La peau de booflo", "Booflo Hide", ("endergetic:booflo_hide", 2), "corrock", 1,
        "Le booflo flotte et rebondit. Sa peau fait un gilet qui ralentit les chutes.", "The booflo floats and bounces. Its hide makes a vest that slows falls.")
    c.a("gilet", "Le gilet de booflo", "The Booflo Vest", "endergetic:booflo_vest", "booflo", 2,
        "Plane doucement comme un ballon.", "Float gently like a balloon.")
    c.a("feu_ender", "Le feu de camp de l'Ender", "The Ender Campfire", "endergetic:ender_campfire", "corrock", 1,
        "Des flammes violettes, pour une ambiance mystérieuse.", "Purple flames, for a mysterious mood.", opt=True)
    c.sec("Enlightend", "Enlightend")
    c.a("bismuth", "Le bismuth", "Bismuth", ("enlightened_end:bismuth_ingot", 4), "pierre_end", 1,
        "Enlightend ajoute des biomes colorés à l'End, et de nouveaux métaux.", "Enlightend adds colourful biomes to the End, and new metals.")
    c.a("irradium", "L'irradium", "Irradium", ("enlightened_end:irradium_bar", 4), "bismuth", 2,
        "Un métal qui brille d'une lueur inquiétante.", "A metal that glows with an unsettling light.")
    c.a("four_nucleaire", "Le four nucléaire", "The Nuclear Furnace", "enlightened_end:nuclear_furnace", "irradium", 1,
        "Il cuit très vite. Très, très vite.", "It smelts very fast. Very, very fast.")
    c.a("adamantite", "L'adamantite", "Adamantite", ("enlightened_end:adamantite_ingot", 4), "irradium", 2,
        "Le métal le plus dur de l'End.", "The hardest metal of the End.")
    c.a("armure_adamantite", "L'armure d'adamantite", "Adamantite Armor", "enlightened_end:adamantite_armor_chestplate", "adamantite", 3,
        "Le sommet de l'équipement de l'End.", "The pinnacle of End gear.")
    c.a("malachite", "La malachite", "Malachite", ("enlightened_end:malachite", 4), "bismuth", 1,
        "Des cristaux verts qui réfléchissent les lasers.", "Green crystals that reflect lasers.", opt=True)
    c.a("maitre_end", "Maître de l'End", "Master of the End", M.t_check("Le bout du monde est à moi", "The end of the world is mine"),
        ["elytres", "gilet", "armure_adamantite", "fusees"], 4,
        "Le dragon dort, les îles chantent, et toi tu voles au-dessus du vide.",
        "The dragon sleeps, the islands sing, and you fly above the void.")
    return c
