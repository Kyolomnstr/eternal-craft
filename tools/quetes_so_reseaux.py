"""Voie du Soleil : energie et reseaux (Powah, Extreme Reactors, Flux Networks, AE2 et extensions,
Integrated Dynamics, ComputerCraft). Les cles de la 0.6.0 sont gardees. Voir quetes.py pour l'API."""


def energie(M):
    c = M.chap("energie", "soleil_reseaux", "Énergie", "Power", "powah:energizing_orb",
               "Powah, Extreme Reactors et Flux Networks : produire, stocker et transporter beaucoup, beaucoup d'énergie.",
               "Powah, Extreme Reactors and Flux Networks: making, storing and moving a lot, a lot of power.", True)
    c.sec("Powah : les bases", "Powah: the Basics")
    c.a("livre_powah", "Le livre de Powah", "The Powah Book", "powah:book", (), 0,
        "Toutes les machines de Powah, expliquées page après page.|Sa recette est dans JEI. Lis-le avant de construire ton premier réacteur.",
        "Every Powah machine, explained page after page.|Its recipe is in JEI. Read it before building your first reactor.")
    c.a("uraninite", "L'uraninite", "Uraninite", ("powah:uraninite", 8), (), 1,
        "Un minerai qui brille doucement dans le noir.|On la trouve en profondeur ; elle sert aux générateurs et aux réacteurs.",
        "An ore that glows softly in the dark.|It is found deep down; it is used in generators and reactors.")
    c.a("pate", "La pâte diélectrique", "Dielectric Paste", ("powah:dielectric_paste", 16), (), 1,
        "Le liant de toutes les machines de Powah.", "The binder of every Powah machine.")
    c.a("orbe", "L'orbe énergisant", "The Energizing Orb", "powah:energizing_orb", (), 1,
        "Des tiges autour, des objets dedans : l'énergie les transforme.", "Rods around, items inside: power transforms them.")
    c.a("tige", "La tige énergisante", "The Energizing Rod", ("powah:energizing_rod_starter", 4), "orbe", 1,
        "Plus il y a de tiges, plus ça va vite.", "The more rods, the faster it goes.")
    c.a("acier_energise", "L'acier énergisé", "Energized Steel", ("powah:steel_energized", 8), "tige", 1,
        "Du fer et de l'or chargés ensemble dans l'orbe.", "Iron and gold charged together in the orb.")
    c.a("cellule", "La cellule d'énergie", "The Energy Cell", "powah:energy_cell_starter", "pate", 1,
        "Pour stocker.", "For storing.")
    c.a("cables_powah", "Les câbles d'énergie", "Energy Cables", ("powah:energy_cable_starter", 16), "pate", 1,
        "L'énergie va du générateur aux machines.", "Power goes from generator to machines.")
    c.a("solaire", "Le panneau solaire de Powah", "The Powah Solar Panel", "powah:solar_panel_starter", "pate", 1,
        "Encore le Soleil, toujours le Soleil.", "The Sun again, always the Sun.")
    c.a("thermo", "Le générateur thermique", "The Thermo Generator", "powah:thermo_generator_starter", "pate", 1,
        "De la lave et de la glace, et c'est parti.", "Lava and ice, and off it goes.")
    c.a("furnator", "Le furnator et le magmator", "The Furnator and Magmator", ["powah:furnator_starter", "powah:magmator_starter"], "pate", 1,
        "L'un brûle du charbon, l'autre de la lave.", "One burns coal, the other lava.")
    c.a("transmetteur", "Le transmetteur de joueur", "The Player Transmitter", "powah:player_transmitter_starter", "cellule", 1,
        "Il recharge les objets que tu portes, où que tu sois.", "It charges the items you carry, wherever you are.", opt=True)
    c.a("ender", "La cellule de l'Ender", "The Ender Cell", ["powah:ender_core", "powah:ender_cell_starter"], "cellule", 1,
        "Une énergie partagée à travers les dimensions.", "Power shared across dimensions.", opt=True)
    c.sec("Powah : les cristaux", "Powah: the Crystals")
    c.a("blazing", "Le cristal flamboyant", "The Blazing Crystal", ("powah:crystal_blazing", 4), "acier_energise", 1,
        "De la poudre de blaze chargée d'énergie. Le palier suivant.", "Blaze powder charged with power. The next tier.")
    c.a("niotic", "Le cristal niotique", "The Niotic Crystal", ("powah:crystal_niotic", 4), "blazing", 1,
        "Un diamant énergisé.", "An energized diamond.")
    c.a("spirited", "Le cristal spirituel", "The Spirited Crystal", ("powah:crystal_spirited", 4), "niotic", 2,
        "Une émeraude énergisée.", "An energized emerald.")
    c.a("nitro", "Le cristal nitro", "The Nitro Crystal", ("powah:crystal_nitro", 4), "spirited", 3,
        "Le cristal le plus puissant de Powah. L'étoile du Nether s'y cache.", "Powah's most powerful crystal. A Nether star hides inside.")
    c.a("reacteur_powah", "Le réacteur de Powah", "The Powah Reactor", ("powah:reactor_starter", 36), ["orbe", "thermo"], 2,
        "Un gros bloc d'énergie, à refroidir avec soin.", "A big block of power, to be cooled carefully.")
    c.a("reacteur_nitro", "Le réacteur nitro", "The Nitro Reactor", ("powah:reactor_nitro", 36), ["nitro", "reacteur_powah"], 3,
        "La même chose, en bien, bien plus fort.", "The same thing, but much, much stronger.", opt=True)
    c.sec("Extreme Reactors", "Extreme Reactors")
    c.a("yellorium", "Le yellorium", "Yellorium", ("bigreactors:yellorium_ingot", 8), (), 1,
        "Un métal radioactif jaune. Ne le mange pas.|On le trouve sous terre ; il alimente les réacteurs d'Extreme Reactors.",
        "A yellow radioactive metal. Don't eat it.|It is found underground; it fuels Extreme Reactors.")
    c.a("graphite", "Le graphite", "Graphite", ("bigreactors:graphite_ingot", 8), "yellorium", 1,
        "Du charbon cuit deux fois. Il ralentit les neutrons... et c'est une bonne chose.",
        "Coal cooked twice. It slows neutrons down... and that's a good thing.")
    c.a("reacteur", "Le grand réacteur", "The Big Reactor", ["bigreactors:basic_reactorcontroller", ("bigreactors:basic_reactorcasing", 26),
                                                           ("bigreactors:basic_reactorfuelrod", 1)], "yellorium", 3,
        "Un réacteur à fission, à construire bloc par bloc. Son énergie alimente toute une base.",
        "A fission reactor, built block by block. Its power runs a whole base.")
    c.a("barres", "Barres de contrôle et accès", "Control Rods and Access Ports",
        ["bigreactors:basic_reactorcontrolrod", "bigreactors:basic_reactorsolidaccessport", "bigreactors:basic_reactorpowertapfe_passive"], "reacteur", 1,
        "Une barre au-dessus de chaque colonne de combustible, un port pour remplir, une prise pour l'énergie.",
        "A rod above each fuel column, a port to fill it, a tap for the power.")
    c.a("cyanite", "La cyanite", "Cyanite", ("bigreactors:cyanite_ingot", 8), "reacteur", 1,
        "Le déchet du réacteur. Mais rien ne se perd.", "The reactor's waste. But nothing is lost.")
    c.a("blutonium", "Le blutonium", "Blutonium", ("bigreactors:blutonium_ingot", 4), "cyanite", 2,
        "La cyanite retraitée redevient un combustible.", "Reprocessed cyanite becomes fuel again.")
    c.a("turbine", "La turbine", "The Turbine",
        ["bigreactors:basic_turbinecontroller", ("bigreactors:basic_turbinecasing", 26), "bigreactors:basic_turbinerotorbearing",
         ("bigreactors:basic_turbinerotorshaft", 4), ("bigreactors:basic_turbinerotorblade", 8)], "reacteur", 3,
        "Le réacteur fait de la vapeur, la turbine en fait de l'énergie. Beaucoup plus qu'avant.",
        "The reactor makes steam, the turbine makes power from it. Much more than before.")
    c.a("retraitement", "Le retraiteur", "The Reprocessor", ["bigreactors:reprocessorcontroller", ("bigreactors:reprocessorcasing", 8)], "cyanite", 1,
        "Pour transformer les déchets en combustible, en grand.", "To turn waste into fuel, on a large scale.", opt=True)
    c.a("ludicrite", "La ludicrite", "Ludicrite", ("bigreactors:ludicrite_ingot", 4), "blutonium", 2,
        "Le métal le plus absurde d'Extreme Reactors, pour les turbines les plus folles.",
        "Extreme Reactors' most absurd metal, for the craziest turbines.", opt=True)
    c.a("reacteur_renforce", "Le réacteur renforcé", "The Reinforced Reactor",
        ["bigreactors:reinforced_reactorcontroller", ("bigreactors:reinforced_reactorcasing", 26)], "turbine", 3,
        "Plus grand, plus solide, plus puissant.", "Bigger, sturdier, more powerful.")
    c.sec("Flux Networks", "Flux Networks")
    c.a("flux", "La poussière de flux", "Flux Dust", ("fluxnetworks:flux_dust", 16), (), 1,
        "De la redstone écrasée sur de l'obsidienne, au fond du monde.|Jette de la redstone sur de l'obsidienne posée au-dessus du fond du monde, puis pose un bloc par-dessus.",
        "Redstone crushed onto obsidian, at the bottom of the world.|Drop redstone on obsidian placed just above the world's floor, then place a block on top.")
    c.a("coeur_flux", "Le cœur de flux", "The Flux Core", ("fluxnetworks:flux_core", 2), "flux", 1,
        "Le cœur de chaque appareil de Flux Networks.", "The heart of every Flux Networks device.")
    c.a("prises", "Prise et point de flux", "Flux Plug and Point", ["fluxnetworks:flux_plug", "fluxnetworks:flux_point"], "coeur_flux", 2,
        "La prise reçoit l'énergie, le point la rend, n'importe où, sans câble.", "The plug takes power in, the point gives it out, anywhere, with no cable.")
    c.a("stockage_flux", "Le stockage de flux", "Flux Storage", "fluxnetworks:basic_flux_storage", "prises", 1,
        "Une réserve pour tout ton réseau.", "A reserve for your whole network.")
    c.a("controleur_flux", "Le contrôleur de flux", "The Flux Controller", "fluxnetworks:flux_controller", "prises", 1,
        "Il recharge les objets des joueurs du réseau.", "It charges the items of the network's players.", opt=True)
    c.a("reseau_flux", "Une base sans câbles", "A Cable-Free Base", M.t_check("Mon réseau de flux marche", "My flux network works"),
        ["stockage_flux", "reacteur"], 3,
        "Toute l'énergie de ta base, partagée sans un seul câble, même entre dimensions.",
        "All your base's power, shared without a single cable, even across dimensions.")
    return c


def ae2(M):
    c = M.chap("ae2", "soleil_reseaux", "Applied Energistics 2", "Applied Energistics 2", "ae2:controller",
               "Le stockage numérique : tous tes objets dans un seul terminal, l'autocraft, puis l'espace et le quantique.",
               "Digital storage: all your items in one terminal, autocrafting, then space and quantum.")
    c.sec("Les cristaux", "The Crystals")
    c.a("certus", "Le quartz certus", "Certus Quartz", ("ae2:certus_quartz_crystal", 8), (), 1,
        "Un cristal qui pousse... si on l'aide un peu.|Les géodes de certus se trouvent sous terre, comme les géodes d'améthyste.",
        "A crystal that grows... if you help it a little.|Certus geodes are found underground, like amethyst geodes.")
    c.a("meteorite", "La météorite", "The Meteorite", M.t_check("J'ai trouvé une météorite", "I found a meteorite"), "certus", 1,
        "Un cratère, de la pierre céleste, et un mystérieux cube au centre.|Le compas à météorite (en certus) montre la plus proche. Le cube contient les quatre presses d'inscription.",
        "A crater, sky stone, and a mysterious cube in the middle.|The meteorite compass (made of certus) points to the nearest one. The cube holds the four inscriber presses.",
        icon="ae2:sky_stone_block")
    c.a("accelerateur", "L'accélérateur de croissance", "The Growth Accelerator", "ae2:growth_accelerator", "chargeur", 1,
        "Le certus pousse bien plus vite à côté.|Pose-le contre un bourgeon de certus et donne-lui de l'énergie.",
        "Certus grows much faster next to it.|Place it against a budding certus block and give it power.")
    c.a("chargeur", "Le chargeur", "The Charger", "ae2:charger", "certus", 1,
        "Un peu d'énergie, et le certus se charge.", "A little power, and the certus gets charged.")
    c.a("fluix", "Le cristal de fluix", "Fluix Crystal", ("ae2:fluix_crystal", 8), "chargeur", 1,
        "Certus chargé, redstone et quartz du Nether, jetés dans l'eau.", "Charged certus, redstone and Nether quartz, thrown into water.")
    c.a("inscripteur", "L'inscripteur", "The Inscriber", "ae2:inscriber", "certus", 2,
        "La machine qui grave les circuits.|Les presses d'inscription se trouvent dans les météorites.",
        "The machine that etches circuits.|Inscriber presses are found in meteorites.")
    c.a("silicium", "Le silicium", "Silicon", ("ae2:silicon", 8), "inscripteur", 1,
        "Du quartz cuit au four. Il deviendra le cœur de chaque processeur.", "Quartz baked in a furnace. It will become the heart of every processor.")
    c.a("processeurs", "Les trois processeurs", "The Three Processors", ["ae2:logic_processor", "ae2:calculation_processor", "ae2:engineering_processor"],
        "inscripteur", 2, "Logique, calcul, ingénierie : les cerveaux de ton réseau.", "Logic, calculation, engineering: the brains of your network.")
    c.sec("Le premier réseau", "The First Network")
    c.a("cable", "Les câbles de fluix", "Fluix Cables", ("ae2:fluix_glass_cable", 16), "fluix", 1,
        "Le système nerveux du réseau.", "The network's nervous system.")
    c.a("energie_ae", "L'énergie du réseau", "Network Power", ["ae2:energy_acceptor", "ae2:energy_cell"], "cable", 1,
        "Le réseau boit de l'énergie : un accepteur pour la faire entrer, une cellule pour la garder.",
        "The network drinks power: an acceptor to take it in, a cell to keep it.")
    c.a("terminal", "Le terminal", "The Terminal", "ae2:terminal", ["processeurs", "cable"], 1,
        "La fenêtre sur tout ton stockage.", "The window onto all your storage.")
    c.a("lecteur", "Le lecteur ME", "The ME Drive", "ae2:drive", "processeurs", 1,
        "Il accueille les cellules de stockage.", "It holds storage cells.")
    c.a("cellule", "Une cellule de 1k", "A 1k Cell", "ae2:item_storage_cell_1k", "lecteur", 1,
        "Petite, mais c'est un début.", "Small, but it's a start.")
    c.a("reseau", "Ton premier réseau", "Your First Network", M.t_check("Mon réseau marche", "My network works"), ["terminal", "cellule"], 3,
        "Un lecteur, une cellule, un terminal, de l'énergie : tous tes objets au même endroit.",
        "A drive, a cell, a terminal, power: all your items in one place.")
    c.a("canaux", "Les canaux", "Channels", M.t_check("J'ai compris les canaux", "I understand channels"), "reseau", 0,
        "Un câble normal porte 8 canaux, un câble dense 32.|Chaque appareil utilise un canal. Au-delà de 8 appareils, il faut un contrôleur et des câbles denses.",
        "A normal cable carries 8 channels, a dense cable 32.|Each device uses a channel. Beyond 8 devices you need a controller and dense cables.",
        icon="ae2:fluix_smart_cable")
    c.a("controleur", "Le contrôleur", "The Controller", "ae2:controller", "reseau", 2,
        "Pour les grands réseaux, avec beaucoup de canaux.", "For big networks, with lots of channels.")
    c.a("dense", "Les câbles denses", "Dense Cables", ("ae2:fluix_covered_dense_cable", 8), "controleur", 1,
        "Quatre fois plus de canaux dans un seul câble.", "Four times more channels in a single cable.")
    c.a("terminal_craft", "Le terminal d'artisanat", "The Crafting Terminal", "ae2:crafting_terminal", "reseau", 1,
        "Fabrique directement avec ce qui est stocké.", "Craft directly with what is stored.")
    c.a("bus", "Bus d'import et d'export", "Import and Export Buses", ["ae2:import_bus", "ae2:export_bus"], "reseau", 1,
        "Le réseau aspire et recrache les objets.", "The network sucks items in and spits them out.")
    c.a("bus_stockage", "Le bus de stockage", "The Storage Bus", "ae2:storage_bus", "bus", 1,
        "Un coffre, un tiroir ou un baril devient une partie du réseau.", "A chest, a drawer or a barrel becomes part of the network.")
    c.a("cartes", "Les cartes d'amélioration", "Upgrade Cards", ["ae2:capacity_card", "ae2:speed_card"], "bus", 1,
        "Plus de filtres, plus de vitesse.", "More filters, more speed.")
    c.a("emetteur", "L'émetteur de niveau", "The Level Emitter", "ae2:level_emitter", "bus", 1,
        "Un signal de redstone quand il reste moins de 64 lingots, par exemple.", "A redstone signal when fewer than 64 ingots are left, for example.", opt=True)
    c.a("fluides_ae", "Stocker les fluides", "Storing Fluids", "ae2:fluid_storage_cell_1k", "cellule", 1,
        "Le réseau garde aussi l'eau, la lave et tout ce qui coule.", "The network also keeps water, lava and everything that flows.")
    c.a("cellule_64k", "Une cellule de 64k", "A 64k Cell", "ae2:item_storage_cell_64k", "cellule", 2,
        "Beaucoup, beaucoup de place.", "Lots and lots of room.")
    c.a("cellule_256k", "Une cellule de 256k", "A 256k Cell", "ae2:item_storage_cell_256k", "cellule_64k", 2,
        "La plus grande cellule d'AE2.", "AE2's biggest cell.")
    c.sec("L'autocraft", "Autocrafting")
    c.a("assembleur", "L'assembleur moléculaire", "The Molecular Assembler", ["ae2:molecular_assembler", "ae2:pattern_provider", ("ae2:blank_pattern", 4)],
        "terminal_craft", 2, "Il fabrique tout seul, selon tes schémas.", "It crafts by itself, following your patterns.")
    c.a("encodage", "Le terminal d'encodage", "The Pattern Encoding Terminal", "ae2:pattern_encoding_terminal", "assembleur", 1,
        "Pour écrire les schémas : ce qui entre, ce qui sort.", "To write patterns: what goes in, what comes out.")
    c.a("interface", "L'interface", "The Interface", "ae2:interface", "assembleur", 1,
        "Elle garde toujours un peu de chaque objet sous la main, pour les machines.", "It always keeps a little of each item at hand, for machines.")
    c.a("cpu", "Le processeur d'artisanat", "The Crafting CPU", ["ae2:crafting_unit", "ae2:crafting_accelerator"], "assembleur", 2,
        "Il organise les grandes commandes, étape par étape.", "It organises big orders, step by step.")
    c.a("stockage_cpu", "Le stockage d'artisanat", "Crafting Storage", "ae2:4k_crafting_storage", "cpu", 1,
        "Plus le processeur a de mémoire, plus la commande peut être grande.", "The more memory the CPU has, the bigger the order can be.")
    c.a("autocraft", "L'autocraft", "Autocrafting", M.t_check("Je demande, il fabrique", "I ask, it crafts"), "cpu", 3,
        "Tu demandes 64 circuits, le réseau s'occupe de tout. Le rêve.", "You ask for 64 circuits, the network handles everything. The dream.")
    c.a("acces_schemas", "Le terminal d'accès aux schémas", "The Pattern Access Terminal", "ae2:pattern_access_terminal", "autocraft", 1,
        "Tous tes schémas, de toutes tes machines, sur un seul écran.", "All your patterns, from all your machines, on one screen.")
    c.a("sans_fil", "Le terminal sans fil", "The Wireless Terminal", "ae2:wireless_terminal", "autocraft", 2,
        "Ton réseau dans ta poche.", "Your network in your pocket.")
    c.a("point_acces", "Le point d'accès sans fil", "The Wireless Access Point", "ae2:wireless_access_point", "sans_fil", 1,
        "Sans lui, le terminal sans fil ne capte rien.", "Without it, the wireless terminal picks up nothing.")
    c.a("universel", "Le terminal universel", "The Universal Terminal", "ae2wtlib:wireless_universal_terminal", "sans_fil", 2,
        "AE2 Wireless Terminals : tous les terminaux sans fil en un seul.", "AE2 Wireless Terminals: every wireless terminal in one.", opt=True)
    c.a("singularite", "La singularité", "The Singularity", "ae2:singularity", "autocraft", 3,
        "De la matière si compressée qu'elle tord l'espace. Elle servira pour l'Éternité.",
        "Matter so compressed it bends space. It will serve for Eternity.")
    c.sec("Au-delà", "Beyond")
    c.a("quantique", "Le pont quantique", "The Quantum Bridge", [("ae2:quantum_ring", 8), "ae2:quantum_link", ("ae2:quantum_entangled_singularity", 2)],
        "singularite", 2,
        "Deux anneaux, deux singularités intriquées : un réseau relié à travers les dimensions.",
        "Two rings, two entangled singularities: a network linked across dimensions.")
    c.a("tunnel", "Les tunnels P2P", "P2P Tunnels", ("ae2:me_p2p_tunnel", 2), "controleur", 1,
        "Faire passer 32 canaux dans un seul.", "Squeeze 32 channels through one.")
    c.a("spatial", "Le stockage spatial", "Spatial Storage", ["ae2:spatial_io_port", ("ae2:spatial_pylon", 4), "ae2:spatial_storage_cell_2"], "quantique", 2,
        "Mettre une pièce entière dans une cellule. Avec ce qu'il y a dedans.", "Put a whole room inside a cell. Along with what's in it.", opt=True)
    c.a("plans", "Plans de formation et d'annihilation", "Formation and Annihilation Planes", ["ae2:formation_plane", "ae2:annihilation_plane"], "bus", 1,
        "Le réseau pose et casse des blocs tout seul.", "The network places and breaks blocks by itself.", opt=True)
    c.a("canon_matiere", "Le canon à matière", "The Matter Cannon", "ae2:matter_cannon", "processeurs", 1,
        "Une arme qui tire... des objets.", "A weapon that fires... items.", opt=True)
    c.sec("Les extensions", "The Add-ons")
    c.a("mega", "MEGA Cells", "MEGA Cells", ["megacells:item_storage_cell_1m", "megacells:accumulation_processor"], "cellule_256k", 2,
        "Des cellules d'un million d'octets, et des processeurs d'artisanat géants.", "Million-byte cells, and giant crafting processors.")
    c.a("mega_cpu", "Le grand processeur", "The MEGA Crafting Unit", "megacells:mega_crafting_unit", "mega", 1,
        "Pour des commandes qui feraient pleurer un processeur ordinaire.", "For orders that would make an ordinary CPU cry.", opt=True)
    c.a("ex_fournisseur", "Les fournisseurs étendus", "Extended Pattern Providers", ["expatternprovider:ex_pattern_provider", "expatternprovider:ex_interface"], "autocraft", 1,
        "ExtendedAE : plus de schémas, plus de place, dans les mêmes blocs.", "ExtendedAE: more patterns, more room, in the same blocks.")
    c.a("connecteur", "Le connecteur sans fil", "The Wireless Connector", ("expatternprovider:wireless_connect", 2), "ex_fournisseur", 1,
        "Deux parties du réseau reliées sans câble.", "Two parts of the network linked without cable.", opt=True)
    c.a("matrice", "La matrice d'assemblage", "The Assembler Matrix", ("expatternprovider:assembler_matrix_frame", 8), "ex_fournisseur", 2,
        "Un assembleur géant à plusieurs blocs, qui fabrique tout en parallèle.", "A giant multiblock assembler that crafts everything in parallel.", opt=True)
    c.a("disques", "Les disques", "Disk Drives", "ae2things:disk_drive_1k", "cellule", 1,
        "AE2 Things : des cellules qui gardent les objets avec toutes leurs données.", "AE2 Things: cells that keep items with all their data.", opt=True)
    c.a("mega_disques", "Les grands disques", "MEGA Disk Drives", "ae2_mega_things:item_disk_drive_1m", ["disques", "mega"], 1,
        "AE2 Mega Things : les disques d'AE2 Things, en version MEGA.", "AE2 Mega Things: AE2 Things disks, MEGA-sized.", opt=True)
    c.a("chimique", "Les cellules chimiques", "Chemical Cells", "appmek:chemical_storage_cell_1k", "fluides_ae", 1,
        "Applied Mekanistics : les gaz de Mekanism dans ton réseau.", "Applied Mekanistics: Mekanism gases in your network.", opt=True)
    c.a("source_ae", "Les cellules de source", "Source Cells", "arseng:source_storage_cell_1k", "fluides_ae", 1,
        "ArsEngineering : la source d'Ars Nouveau stockée comme un objet.", "ArsEngineering: Ars Nouveau source stored like an item.", opt=True)
    c.a("mana_ae", "Les cellules de mana", "Mana Cells", "appbot:mana_storage_cell_1k", "fluides_ae", 1,
        "Applied Botanics : le mana de Botania dans ton réseau.", "Applied Botanics: Botania mana in your network.", opt=True)
    return c


def integrated(M):
    c = M.chap("integrated", "soleil_reseaux", "Integrated Dynamics", "Integrated Dynamics", "integrateddynamics:logic_programmer",
               "Câbles, lecteurs et variables : une base qui réfléchit toute seule. Pour ceux qui aiment programmer.",
               "Cables, readers and variables: a base that thinks for itself. For those who like programming.", True)
    c.sec("Le menril", "Menril")
    c.a("menril", "L'arbre de menril", "The Menril Tree", ("integrateddynamics:menril_log", 8), (), 1,
        "Un arbre bleuté qui pousse dans les forêts sombres. Sa résine est la base de tout.|Le livre « On the Dynamics of Integration » explique tout le mod.",
        "A bluish tree that grows in dark forests. Its resin is the base of everything.|The book \"On the Dynamics of Integration\" explains the whole mod.")
    c.a("presse", "La presse", "The Squeezer", "integrateddynamics:squeezer", "menril", 1,
        "Saute dessus : la bûche rend sa résine.", "Jump on it: the log gives up its resin.")
    c.a("bassin", "Le bassin de séchage", "The Drying Basin", "integrateddynamics:drying_basin", "presse", 1,
        "La résine sèche et devient un cristal de menril.", "The resin dries and becomes a menril crystal.")
    c.a("cristal", "Le menril cristallisé", "Crystalized Menril", ("integrateddynamics:crystalized_menril_chunk", 16), "bassin", 1,
        "Le matériau de tous les câbles et lecteurs.", "The material of every cable and reader.")
    c.a("mecanique", "Presse et bassin mécaniques", "Mechanical Squeezer and Basin",
        ["integrateddynamics:mechanical_squeezer", "integrateddynamics:mechanical_drying_basin"], "cristal", 1,
        "La même chose, en automatique.", "The same thing, automated.", opt=True)
    c.sec("Lire et écrire", "Reading and Writing")
    c.a("cable", "Les câbles logiques", "Logic Cables", ("integrateddynamics:cable", 16), "cristal", 1,
        "Le réseau d'Integrated Dynamics.", "Integrated Dynamics' network.")
    c.a("programmeur", "Le programmeur logique", "The Logic Programmer", "integrateddynamics:logic_programmer", "cable", 2,
        "Ici, tu écris les variables : des nombres, des conditions, des listes.", "This is where you write variables: numbers, conditions, lists.")
    c.a("variables", "Cartes de variable", "Variable Cards", [("integrateddynamics:variable", 8), "integrateddynamics:variablestore"], "programmeur", 1,
        "Une carte garde une valeur ou une opération.", "A card holds a value or an operation.")
    c.a("lecteur", "Le lecteur d'inventaire", "The Inventory Reader", "integrateddynamics:part_inventory_reader", "cable", 1,
        "Il lit ce que contient un coffre.", "It reads what a chest holds.")
    c.a("ecran", "Le panneau d'affichage", "The Display Panel", "integrateddynamics:part_display_panel", "lecteur", 1,
        "Il montre une valeur sur un mur.", "It shows a value on a wall.")
    c.a("redstone", "Lire et écrire la redstone", "Reading and Writing Redstone",
        ["integrateddynamics:part_redstone_reader", "integrateddynamics:part_redstone_writer"], "lecteur", 1,
        "Si le coffre est presque vide, allume la machine.", "If the chest is nearly empty, switch the machine on.")
    c.a("lecteurs", "Monde et entités", "World and Entities", ["integrateddynamics:part_world_reader", "integrateddynamics:part_entity_reader"], "lecteur", 1,
        "Le temps, la lumière, les monstres qui approchent...", "The weather, the light, approaching monsters...", opt=True)
    c.a("batterie", "La batterie", "The Battery", ["integrateddynamics:coal_generator", "integrateddynamics:energy_battery"], "cable", 1,
        "Un peu d'énergie pour les parties qui en ont besoin.", "A little power for the parts that need it.")
    c.a("logique", "Une base qui réfléchit", "A Base That Thinks", M.t_check("Ma première logique marche", "My first logic works"), ["variables", "redstone"], 3,
        "Une condition, une action. Ta base prend ses propres décisions.", "A condition, an action. Your base makes its own decisions.")
    c.sec("Tunnels et terminaux", "Tunnels and Terminals")
    c.a("tunnels", "Importer et exporter", "Importing and Exporting", ["integratedtunnels:part_importer_item", "integratedtunnels:part_exporter_item"], "logique", 1,
        "Integrated Tunnels : les objets suivent tes règles, pas l'inverse.", "Integrated Tunnels: items follow your rules, not the other way round.")
    c.a("interface", "Les interfaces", "Interfaces", ["integratedtunnels:part_interface_item", "integratedtunnels:part_interface_fluid"], "tunnels", 1,
        "Tous les coffres du réseau vus comme un seul.", "Every chest on the network seen as one.")
    c.a("terminal", "Le terminal de stockage", "The Storage Terminal", "integratedterminals:part_terminal_storage", "interface", 2,
        "Integrated Terminals : voir et prendre tout ce qui est sur le réseau.", "Integrated Terminals: see and take everything on the network.")
    c.a("portable", "Le terminal portable", "The Portable Terminal", "integratedterminals:terminal_storage_portable", "terminal", 1,
        "Le réseau dans ta poche.", "The network in your pocket.", opt=True)
    c.a("artisanat", "L'artisanat automatique", "Automatic Crafting", ["integratedcrafting:part_interface_crafting", "integratedcrafting:part_crafting_writer"], "terminal", 2,
        "Integrated Crafting : des recettes sur cartes, et le réseau fabrique.", "Integrated Crafting: recipes on cards, and the network crafts.", opt=True)
    c.a("simulateur", "Le simulateur de joueur", "The Player Simulator", "integratedtunnels:part_player_simulator", "tunnels", 2,
        "Une partie qui fait tout ce qu'un joueur ferait : clic droit, clic gauche...", "A part that does everything a player would: right-click, left-click...", opt=True)
    c.a("monde", "Casser et poser des blocs", "Breaking and Placing Blocks",
        ["integratedtunnels:part_importer_world_block", "integratedtunnels:part_exporter_world_block"], "tunnels", 1,
        "Une carrière ou une ferme, entièrement programmée.", "A quarry or a farm, fully programmed.", opt=True)
    return c


def ordinateurs(M):
    c = M.chap("ordinateurs", "soleil_reseaux", "Ordinateurs", "Computers", "computercraft:computer_advanced",
               "ComputerCraft et Advanced Peripherals : de vrais ordinateurs, des tortues qui creusent, et ta base sur écran.",
               "ComputerCraft and Advanced Peripherals: real computers, digging turtles, and your base on screen.", True)
    c.sec("L'ordinateur", "The Computer")
    c.a("ordinateur", "L'ordinateur", "The Computer", "computercraft:computer_normal", (), 1,
        "Un écran, un clavier, et le langage Lua.|Ouvre-le et tape « help ». Les programmes s'écrivent avec « edit ».",
        "A screen, a keyboard, and the Lua language.|Open it and type \"help\". Programs are written with \"edit\".")
    c.a("disque", "Le lecteur de disquette", "The Disk Drive", ["computercraft:disk_drive", "computercraft:disk"], "ordinateur", 1,
        "Pour emporter et partager tes programmes.", "To carry and share your programs.")
    c.a("ecran", "Le moniteur", "The Monitor", ("computercraft:monitor_advanced", 4), "avance", 1,
        "Plusieurs moniteurs collés font un grand écran.", "Several monitors put together make a big screen.")
    c.a("avance", "L'ordinateur avancé", "The Advanced Computer", "computercraft:computer_advanced", "ordinateur", 2,
        "Des couleurs, et la souris.", "Colours, and the mouse.")
    c.a("modem", "Le modem sans fil", "The Wireless Modem", "computercraft:wireless_modem_normal", "ordinateur", 1,
        "Les ordinateurs se parlent entre eux.", "Computers talk to each other.")
    c.a("poche", "L'ordinateur de poche", "The Pocket Computer", "computercraft:pocket_computer_normal", "modem", 1,
        "Un ordinateur dans ta poche, relié à ta base.", "A computer in your pocket, linked to your base.")
    c.a("imprimante", "Imprimante et haut-parleur", "Printer and Speaker", ["computercraft:printer", "computercraft:speaker"], "ordinateur", 1,
        "Imprimer des livres, jouer de la musique.", "Print books, play music.", opt=True)
    c.sec("Les tortues", "Turtles")
    c.a("tortue", "La tortue", "The Turtle", "computercraft:turtle_normal", "ordinateur", 2,
        "Un petit robot que tu programmes : il creuse, construit et récolte.|Donne-lui une pioche en la fabriquant avec, puis lance le programme « excavate ».",
        "A little robot you program: it digs, builds and harvests.|Give it a pickaxe by crafting it with one, then run the \"excavate\" program.")
    c.a("tortue_avancee", "La tortue avancée", "The Advanced Turtle", "computercraft:turtle_advanced", "tortue", 1,
        "Plus solide, en couleurs.", "Sturdier, in colour.")
    c.a("tortue_mine", "Une tortue au travail", "A Turtle at Work", M.t_check("Ma tortue a creusé toute seule", "My turtle dug on its own"), "tortue", 3,
        "Elle creuse pendant que tu fais autre chose. Le Soleil travaille pour toi.", "It digs while you do something else. The Sun works for you.")
    c.sec("Advanced Peripherals", "Advanced Peripherals")
    c.a("boitier", "Le boîtier de périphérique", "The Peripheral Casing", "advancedperipherals:peripheral_casing", "avance", 1,
        "La base de tous les périphériques avancés.", "The base of every advanced peripheral.")
    c.a("detecteurs", "Les détecteurs", "Detectors", ["advancedperipherals:player_detector", "advancedperipherals:environment_detector"], "boitier", 1,
        "Qui est là ? Quel temps fait-il ? Quelle heure est-il ?", "Who's there? What's the weather? What time is it?")
    c.a("chat", "La boîte de discussion", "The Chat Box", "advancedperipherals:chat_box", "boitier", 1,
        "Ton ordinateur écrit dans le chat. Pratique pour les alertes entre amis.", "Your computer writes in chat. Handy for alerts between friends.")
    c.a("pont_me", "Le pont ME", "The ME Bridge", "advancedperipherals:me_bridge", "boitier", 2,
        "Ton ordinateur lit et commande ton réseau AE2.", "Your computer reads and controls your AE2 network.")
    c.a("inventaire", "Le gestionnaire d'inventaire", "The Inventory Manager", "advancedperipherals:inventory_manager", "boitier", 1,
        "Il range ton inventaire depuis un ordinateur.", "It sorts your inventory from a computer.", opt=True)
    c.a("geo", "Le scanner géologique", "The Geo Scanner", "advancedperipherals:geo_scanner", "boitier", 1,
        "Il trouve les minerais autour de lui.", "It finds the ores around it.", opt=True)
    c.a("colonie", "L'intégrateur de colonie", "The Colony Integrator", "advancedperipherals:colony_integrator", "boitier", 1,
        "Ta colonie MineColonies, ses colons et ses demandes, sur un écran.", "Your MineColonies colony, its colonists and requests, on a screen.", opt=True)
    c.a("tableau_bord", "Le tableau de bord", "The Dashboard", M.t_check("Ma base s'affiche sur écran", "My base shows on screen"), ["ecran", "pont_me"], 3,
        "Stocks, énergie, alertes : tout sur un grand écran.", "Stocks, power, alerts: everything on a big screen.")
    return c
