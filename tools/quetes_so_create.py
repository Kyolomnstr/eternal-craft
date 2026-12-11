"""Voie du Soleil : Create et ses extensions (engrenages, usines, extensions, rails, airs).
Les cles des quetes de la 0.6.0 sont gardees (meme cle, memes taches dans le meme ordre) pour ne perdre
aucune progression. Voir quetes.py pour l'API (M.chap, c.sec, c.a)."""


def engrenages(M):
    c = M.chap("engrenages", "soleil", "Les engrenages", "The Gears", "create:cogwheel",
               "Create : la rotation, les premières machines et le laiton. Le point de départ de la Voie du Soleil.",
               "Create: rotation, the first machines and brass. The starting point of the Path of the Sun.")
    c.sec("La rotation", "Rotation")
    c.a("andesite", "L'alliage d'andésite", "Andesite Alloy", ("create:andesite_alloy", 8), (), 3,
        "De l'andésite, un peu de fer, et le premier rouage du Soleil se met à tourner.|L'alliage d'andésite est la base de presque toutes les machines de Create. Garde-en toujours sous la main.",
        "Some andesite, a little iron, and the first gear of the Sun starts to turn.|Andesite alloy is the base of almost every Create machine. Always keep some at hand.",
        rewards=[M.r_item("create:andesite_alloy", 8), M.r_xp(20)], shape="hexagon", size=2.0)
    c.a("ponder", "Regarder avant de construire", "Look Before You Build", M.t_check("J'ai compris", "Got it"), "andesite", 0,
        "Create a son propre petit théâtre : chaque machine y est montrée en action.|Survole un objet de Create dans JEI ou ton inventaire et garde la touche W enfoncée : une scène animée explique son fonctionnement.",
        "Create has its own little theatre: every machine is shown in action there.|Hover a Create item in JEI or your inventory and hold W: an animated scene explains how it works.",
        icon="create:goggles")
    c.a("arbre", "Arbres de transmission", "Shafts", ("create:shaft", 8), "andesite", 1,
        "Un simple bâton de pierre... qui transporte la force d'un bout à l'autre de ta base.",
        "A simple stone stick... that carries force from one end of your base to the other.",
        rewards=[M.r_item("create:shaft", 8)])
    c.a("rouages", "Rouages", "Cogwheels", [("create:cogwheel", 4), ("create:large_cogwheel", 2)], "andesite", 1,
        "Un grand rouage fait tourner un petit plus vite. Un petit fait tourner un grand plus fort.",
        "A large cog turns a small one faster. A small one turns a large one stronger.",
        rewards=[M.r_item("create:cogwheel", 4), M.r_xp(20)])
    c.a("cle", "La clé de Create", "The Create Wrench", "create:wrench", "andesite", 1,
        "Tourne, démonte, ajuste. Le meilleur ami de l'ingénieur.", "Turn, dismantle, adjust. The engineer's best friend.",
        rewards=[M.r_item("create:andesite_alloy", 4)])
    c.a("lunettes", "Lunettes d'ingénieur", "Engineer's Goggles", "create:goggles", "andesite", 1,
        "Avec elles, tu vois la vitesse et la contrainte de chaque machine. Indispensables.",
        "With them you see the speed and stress of every machine. Essential.", rewards=[M.r_xp(20), M.r_table("butin_soleil")])
    c.a("manivelle", "La manivelle", "The Hand Crank", "create:hand_crank", "arbre", 1,
        "La toute première source de rotation : ton bras.|Clic droit maintenu pour tourner. Fatigant, mais ça marche.",
        "The very first source of rotation: your arm.|Hold right-click to turn it. Tiring, but it works.")
    c.a("roue", "La roue à eau", "The Water Wheel", "create:water_wheel", "arbre", 1,
        "La rivière travaille pour toi, jour et nuit, sans jamais se plaindre.",
        "The river works for you, day and night, without ever complaining.", rewards=[M.r_item("create:shaft", 8), M.r_xp(25)])
    c.a("grande_roue", "La grande roue à eau", "The Large Water Wheel", "create:large_water_wheel", "roue", 1,
        "Plus grande, plus lente, mais bien plus forte.", "Bigger, slower, but much stronger.")
    c.a("moulin", "Le moulin à vent", "The Windmill", ["create:windmill_bearing", ("create:white_sail", 8)], "roue", 1,
        "Le vent, souffle du soleil. Plus il y a de voiles, plus ça tourne fort.",
        "Wind, the breath of the sun. The more sails, the harder it turns.",
        opt=True, rewards=[M.r_item("create:white_sail", 8), M.r_xp(30)])
    c.a("compteurs", "Compteurs de vitesse et de contrainte", "Speed and Stress Gauges", ["create:speedometer", "create:stressometer"], "lunettes", 1,
        "Chaque source a une capacité, chaque machine a un coût.|Si la contrainte dépasse la capacité, tout s'arrête : ajoute une source ou ralentis.",
        "Every source has a capacity, every machine has a cost.|If stress goes over capacity, everything stops: add a source or slow down.")
    c.a("boite", "Boîtes de vitesses et embrayages", "Gearboxes and Clutches", ["create:gearbox", "create:clutch", "create:gearshift"], "rouages", 1,
        "Changer de direction, couper, inverser : tu contrôles la rotation.",
        "Change direction, cut, reverse: you control the rotation.")
    c.a("chaine", "La transmission à chaîne", "The Chain Drive", ("create:encased_chain_drive", 2), "boite", 1,
        "Pour faire passer la rotation sur le côté, sans rouages.", "To pass rotation sideways, without cogs.", opt=True)
    c.sec("Les premières machines", "The First Machines")
    c.a("boitier", "Boîtier en andésite", "Andesite Casing", ("create:andesite_casing", 8), ["arbre", "rouages"], 1,
        "Des planches, un alliage, et tes machines ont enfin un habit.", "Planks, an alloy, and your machines finally have clothes.",
        rewards=[M.r_item("create:andesite_casing", 8)])
    c.a("presse", "La presse mécanique", "The Mechanical Press", "create:mechanical_press", "boitier", 1,
        "Pose un lingot dessous, elle en fait une plaque. Tchac.", "Put an ingot under it and it makes a sheet. Clunk.",
        rewards=[M.r_item("minecraft:iron_ingot", 8), M.r_xp(30)])
    c.a("plaques", "Des plaques de métal", "Metal Sheets", [("create:iron_sheet", 8), ("create:copper_sheet", 8)], "presse", 1,
        "Le fer et le cuivre aplatis servent partout.", "Flattened iron and copper are used everywhere.")
    c.a("melangeur", "Bassin et mélangeur", "Basin and Mixer", ["create:basin", "create:mechanical_mixer"], "boitier", 1,
        "Un bassin, un fouet géant, et la cuisine devient de l'industrie.", "A basin, a giant whisk, and cooking becomes industry.",
        rewards=[M.r_item("create:andesite_alloy", 8), M.r_xp(30)])
    c.a("meule", "La meule", "The Millstone", "create:millstone", "rouages", 1,
        "Elle réduit le gravier, les minerais et les fleurs en poudre. Patiente et infatigable.",
        "It grinds gravel, ores and flowers to powder. Patient and tireless.", rewards=[M.r_item("minecraft:bone_meal", 16)])
    c.a("zinc", "Le zinc", "Zinc", ("create:zinc_ingot", 8), "meule", 1,
        "Un métal gris-bleu, caché sous terre.|On le trouve en profondeur, souvent en grosses veines.",
        "A grey-blue metal, hidden underground.|It is found deep down, often in large veins.")
    c.a("ventilateur", "Le ventilateur", "The Encased Fan", "create:encased_fan", "presse", 1,
        "Derrière un feu, il cuit. Derrière de l'eau, il lave. Derrière de la lave, il fond.",
        "Behind fire it cooks. Behind water it washes. Behind lava it smelts.", rewards=[M.r_item("minecraft:coal", 16), M.r_xp(25)])
    c.a("lavage", "Laver les minerais", "Washing Ores", ("create:crushed_raw_iron", 8), "ventilateur", 1,
        "Un minerai broyé puis lavé rend un peu plus.|Les roues de broyage ou la meule broient ; le ventilateur derrière de l'eau lave.",
        "An ore crushed then washed gives a little more.|Crushing wheels or the millstone crush; a fan behind water washes.")
    c.a("tapis", "Tapis roulants", "Conveyor Belts", [("create:belt_connector", 4), "create:depot"], "presse", 1,
        "Les objets voyagent tout seuls. Toi, tu peux enfin t'asseoir.", "Items travel by themselves. You can finally sit down.",
        rewards=[M.r_item("create:belt_connector", 4), M.r_xp(25)])
    c.a("entonnoirs", "Entonnoirs et tunnels", "Funnels and Tunnels", [("create:andesite_funnel", 2), ("create:andesite_tunnel", 2)], "tapis", 1,
        "Pour faire entrer et sortir les objets des tapis.", "To get items on and off the belts.")
    c.a("perceuse", "Perceuse et scie", "Drill and Saw", ["create:mechanical_drill", "create:mechanical_saw"], "melangeur", 1,
        "Pour creuser et couper sans lever le petit doigt.", "To dig and cut without lifting a finger.",
        rewards=[M.r_item("minecraft:iron_ingot", 8), M.r_xp(30)])
    c.a("recolteuse", "Récolteuse et charrue", "Harvester and Plough", ["create:mechanical_harvester", "create:mechanical_plough"], "perceuse", 1,
        "Une ferme qui se récolte toute seule, sur une machine qui avance.", "A farm that harvests itself, on a moving machine.", opt=True)
    c.a("fluides", "Tuyaux et pompes", "Pipes and Pumps", [("create:fluid_pipe", 8), "create:mechanical_pump", "create:fluid_tank"], "perceuse", 1,
        "L'eau, la lave, le miel... tout ce qui coule peut maintenant voyager.",
        "Water, lava, honey... everything that flows can now travel.",
        opt=True, rewards=[M.r_item("create:fluid_pipe", 8), M.r_xp(30)])
    c.sec("Faire bouger les choses", "Making Things Move")
    c.a("roulement", "Le roulement mécanique", "The Mechanical Bearing", "create:mechanical_bearing", "boitier", 1,
        "Ce qui est collé au roulement tourne avec lui : portes géantes, manèges, moulins.",
        "Whatever is glued to the bearing turns with it: giant doors, carousels, mills.")
    c.a("colle", "La super colle", "Super Glue", "create:super_glue", "roulement", 1,
        "Pour dire à Create quels blocs bougent ensemble.|Avec la colle en main, sélectionne une zone de blocs.",
        "To tell Create which blocks move together.|With the glue in hand, select an area of blocks.")
    c.a("piston", "Le piston mécanique", "The Mechanical Piston", ["create:mechanical_piston", ("create:piston_extension_pole", 4)], "roulement", 1,
        "Un piston qui pousse aussi loin que tu veux.", "A piston that pushes as far as you want.")
    c.a("poulie", "La poulie à corde", "The Rope Pulley", "create:rope_pulley", "piston", 1,
        "Monte et descend des plateformes entières. Un ascenseur, en somme.",
        "Raises and lowers whole platforms. A lift, basically.")
    c.a("ascenseur", "La poulie d'ascenseur", "The Elevator Pulley", "create:elevator_pulley", "poulie", 1,
        "Un vrai ascenseur, avec des étages et un bouton d'appel.", "A real lift, with floors and a call button.", opt=True)
    c.a("chariot", "Le chariot de portique", "The Gantry Carriage", ["create:gantry_carriage", ("create:gantry_shaft", 4)], "piston", 1,
        "Une machine qui glisse le long d'un axe, aller et retour.", "A machine that slides along an axis, back and forth.", opt=True)
    c.a("quartz_rose", "Le quartz rose", "Rose Quartz", ("create:polished_rose_quartz", 4), "presse", 1,
        "Du quartz et de la redstone, poli au papier de verre.|Le papier de verre se tient en main et polit l'objet dans l'autre main.",
        "Quartz and redstone, polished with sandpaper.|Hold sandpaper in one hand and it polishes the item in the other.")
    c.sec("Le laiton", "Brass")
    c.a("laiton", "Le laiton", "Brass", ("create:brass_ingot", 4), ["melangeur", "tapis"], 3,
        "Cuivre et zinc fondus ensemble : la couleur du soleil couchant.|Mélange du cuivre et du zinc dans un bassin chauffé (un brûleur à blaze sous le bassin).",
        "Copper and zinc melted together: the colour of the setting sun.|Mix copper and zinc in a heated basin (a blaze burner under the basin).",
        rewards=[M.r_table("butin_soleil"), M.r_xp(60)], shape="hexagon", size=1.5)
    c.a("tube", "Tubes électroniques", "Electron Tubes", ("create:electron_tube", 4), "laiton", 1,
        "Une petite lueur rouge : la première étincelle d'intelligence de tes machines.",
        "A little red glow: the first spark of intelligence in your machines.",
        rewards=[M.r_item("create:electron_tube", 2), M.r_xp(30)])
    c.a("boitier_laiton", "Boîtier en laiton", "Brass Casing", ("create:brass_casing", 8), "laiton", 1,
        "Des machines plus fines, plus précises, plus... dorées.", "Finer, more precise, more... golden machines.",
        rewards=[M.r_item("create:brass_casing", 4), M.r_xp(30)])
    c.a("mecanisme", "Le mécanisme de précision", "The Precision Mechanism", "create:precision_mechanism", ["tube", "boitier_laiton"], 3,
        "Une horloge du soleil, rouage après rouage, plaque après plaque.|C'est la clé des machines avancées de Create. La suite de la Voie du Soleil t'attend dans « Create : usines ».",
        "A sun clock, cog after cog, sheet after sheet.|It is the key to Create's advanced machines. The rest of the Path of the Sun awaits in \"Create: Factories\".",
        rewards=[M.r_table("butin_soleil"), M.r_table("butin_soleil"), M.r_xp(100)], shape="hexagon", size=2.0)
    return c


def usines(M):
    c = M.chap("usines", "soleil", "Create : usines", "Create: Factories", "create:mechanical_crafter",
               "Après les bases : chaleur, vapeur, logistique, électricité et outils. À faire après « Les engrenages ».",
               "After the basics: heat, steam, logistics, electricity and tools. Do it after \"The Gears\".")
    c.sec("Chaleur et liquides", "Heat and Liquids")
    c.a("bruleur", "Le brûleur à blaze", "The Blaze Burner", "create:blaze_burner", (), 1,
        "Un blaze en cage, nourri au charbon. Il chauffe tes bassins pour le laiton et plus encore.|Capture un blaze avec une cage vide (clic droit).",
        "A caged blaze, fed with coal. It heats your basins for brass and more.|Catch a blaze with an empty cage (right-click).")
    c.a("gateau", "Le gâteau de blaze", "The Blaze Cake", "create:blaze_cake", "bruleur", 1,
        "Un blaze gourmand chauffe beaucoup plus fort : la surchauffe.", "A well-fed blaze burns much hotter: superheating.")
    c.a("remplisseur", "Bec verseur et vidangeur", "Spout and Item Drain", ["create:spout", "create:item_drain"], (), 1,
        "Remplir et vider des récipients sans les mains.", "Filling and emptying containers hands-free.")
    c.a("broyeur", "Les roues de broyage", "Crushing Wheels", ("create:crushing_wheel", 2), (), 2,
        "Deux roues qui tournent face à face : un minerai entre, deux en sortent (ou presque).",
        "Two wheels turning face to face: one ore goes in, two come out (almost).")
    c.a("vapeur", "La machine à vapeur", "The Steam Engine", ["create:steam_engine", ("create:fluid_tank", 4)], "bruleur", 2,
        "Une chaudière, des brûleurs dessous, un piston qui pousse : une énorme source de rotation.|Plus la chaudière est grande et chaude, plus elle accepte de machines à vapeur.",
        "A boiler, burners beneath, a piston that pushes: a huge source of rotation.|The bigger and hotter the boiler, the more steam engines it can run.")
    c.a("sifflet", "Le sifflet à vapeur", "The Steam Whistle", "create:steam_whistle", "vapeur", 1,
        "Parce qu'une usine doit savoir chanter.", "Because a factory should know how to sing.", opt=True)
    c.sec("Automatiser", "Automating")
    c.a("deployeur", "Le déployeur", "The Deployer", "create:deployer", (), 1,
        "Une main mécanique qui fait tout ce que tu ferais : poser, frapper, utiliser.",
        "A mechanical hand that does everything you would: place, hit, use.")
    c.a("bras", "Le bras mécanique", "The Mechanical Arm", "create:mechanical_arm", "deployeur", 2,
        "Il prend ici, il pose là. Infatigable.", "It takes from here, puts down there. Tireless.")
    c.a("assembleur", "L'assembleur mécanique", "The Mechanical Crafter", ("create:mechanical_crafter", 9), "deployeur", 2,
        "Pour les recettes trop grandes pour un établi.", "For recipes too big for a crafting table.")
    c.a("sequence", "Assemblage séquencé", "Sequenced Assembly", "create:precision_mechanism", ["deployeur", "remplisseur"], 1,
        "Plusieurs étapes, dans l'ordre, sur un tapis. C'est ainsi que naît la précision.",
        "Several steps, in order, on a belt. This is how precision is born.")
    c.a("ejecteur", "L'éjecteur à poids", "The Weighted Ejector", "create:weighted_ejector", "deployeur", 1,
        "Il lance les objets par-dessus les obstacles. Précis, et un peu drôle.", "It throws items over obstacles. Precise, and a little funny.")
    c.a("trancheur", "Le trancheur", "The Slicer", "sliceanddice:slicer", "deployeur", 1,
        "Pour automatiser la cuisine de Farmer's Delight.", "To automate Farmer's Delight cooking.")
    c.a("arroseur", "L'arroseur", "The Sprinkler", "sliceanddice:sprinkler", "trancheur", 1,
        "Il arrose les cultures avec le liquide que tu lui donnes.", "It waters crops with whatever liquid you give it.", opt=True)
    c.a("enchantement", "Enchanter à la chaîne", "Enchanting on the Line", "create_enchantment_industry:blaze_enchanter", "remplisseur", 2,
        "L'expérience devient un liquide. Elle se stocke, se transporte, se verse.",
        "Experience becomes a liquid. It can be stored, moved and poured.")
    c.a("canon", "Le canon", "The Cannon", ["createbigcannons:cannon_mount", "createbigcannons:cast_iron_cannon_barrel"], "assembleur", 2,
        "Create Big Cannons : pour défendre la base... ou faire de très gros trous.",
        "Create Big Cannons: to defend the base... or make very big holes.", opt=True)
    c.sec("Logistique", "Logistics")
    c.a("entonnoir_laiton", "Entonnoirs et tunnels en laiton", "Brass Funnels and Tunnels", [("create:brass_funnel", 2), ("create:brass_tunnel", 2)], "sequence", 1,
        "Ils trient, répartissent et filtrent.|Un filtre posé dessus choisit ce qui passe.",
        "They sort, split and filter.|A filter placed on them chooses what goes through.")
    c.a("filtres", "Les filtres", "Filters", ["create:filter", "create:attribute_filter"], "entonnoir_laiton", 1,
        "Par objet ou par propriété : rien ne passe sans ta permission.", "By item or by property: nothing passes without your permission.")
    c.a("goulotte", "Goulottes", "Chutes", [("create:chute", 4), "create:smart_chute"], "entonnoir_laiton", 1,
        "Les objets tombent, et c'est déjà un transport.", "Items fall, and that's already transport.")
    c.a("lien", "Le lien de redstone", "The Redstone Link", ("create:redstone_link", 2), "entonnoir_laiton", 1,
        "Un signal de redstone sans fil, sur deux fréquences d'objets.", "A wireless redstone signal, on two item frequencies.")
    c.a("affichage", "Lien et tableau d'affichage", "Display Link and Board", ["create:display_link", ("create:display_board", 4)], "lien", 1,
        "Ton usine te parle : stocks, vitesse, horaires.", "Your factory talks to you: stocks, speed, schedules.")
    c.a("coffre_fort", "Le coffre-fort", "The Item Vault", ("create:item_vault", 4), "entonnoir_laiton", 1,
        "Un grand stockage qui s'agrandit en collant plusieurs blocs.", "Large storage that grows by putting several blocks together.")
    c.a("colis", "L'emballeur et le colis", "The Packager", ["create:packager", "create:package_frogport"], "coffre_fort", 2,
        "Create emballe les objets en colis et les envoie à travers la base.|La grenouille porte-colis attrape les colis au vol sur un convoyeur à chaîne.",
        "Create wraps items into packages and sends them across the base.|The frogport catches packages from a chain conveyor.")
    c.a("convoyeur", "Le convoyeur à chaîne", "The Chain Conveyor", ("create:chain_conveyor", 2), "colis", 1,
        "Des chaînes suspendues entre les bâtiments, les colis glissent dessus.", "Chains hung between buildings, packages slide along.")
    c.a("stock", "Le guichet de stock", "The Stock Ticker", ["create:stock_ticker", "create:stock_link"], "colis", 2,
        "Commande ce dont tu as besoin, ton entrepôt t'envoie le colis.", "Order what you need, your warehouse sends you the package.")
    c.a("jauge_usine", "La jauge d'usine", "The Factory Gauge", ("create:factory_gauge", 2), "stock", 1,
        "Elle demande les ingrédients, et ton usine fabrique toute seule.", "It requests ingredients, and your factory crafts by itself.", opt=True)
    c.sec("Électricité", "Electricity")
    c.a("moteur", "Le moteur électrique", "The Electric Motor", ["createaddition:electric_motor", "createaddition:alternator"], "sequence", 2,
        "Create Crafts and Additions transforme la rotation en électricité, et inversement.",
        "Create Crafts and Additions turns rotation into electricity, and back.")
    c.a("laminoir", "Le laminoir", "The Rolling Mill", "createaddition:rolling_mill", "moteur", 1,
        "Des plaques, des tiges, des fils.", "Sheets, rods, wires.")
    c.a("fils", "Fils et connecteurs", "Wires and Connectors", ["createaddition:copper_spool", ("createaddition:connector", 4)], "laminoir", 1,
        "L'électricité voyage d'un connecteur à l'autre, par des fils tendus.", "Electricity travels from connector to connector along taut wires.")
    c.a("accumulateur", "L'accumulateur", "The Accumulator", "createaddition:modular_accumulator", "fils", 1,
        "Pour garder l'énergie de la journée.", "To keep the day's energy.")
    c.a("tesla", "La bobine Tesla", "The Tesla Coil", "createaddition:tesla_coil", "accumulateur", 1,
        "Elle recharge les objets... et électrocute les curieux.", "It charges items... and shocks the curious.")
    c.a("bioethanol", "Le bioéthanol", "Bioethanol", "createaddition:bioethanol_bucket", "moteur", 1,
        "Un carburant tiré des plantes, pour les brûleurs et les moteurs.", "A fuel made from plants, for burners and engines.", opt=True)
    c.sec("Schémas et outils", "Schematics and Tools")
    c.a("schema", "La plume à schéma", "The Schematic and Quill", "create:schematic_and_quill", "sequence", 1,
        "Enregistre une construction pour la reproduire ailleurs.", "Save a build to reproduce it elsewhere.")
    c.a("schematicannon", "Le canon à schéma", "The Schematicannon", ["create:schematic_table", "create:schematicannon"], "schema", 2,
        "Il reconstruit ton schéma bloc par bloc, en tirant des blocs. Pratique entre amis.",
        "It rebuilds your schematic block by block, firing blocks. Handy between friends.")
    c.a("scaphandre", "Le scaphandre en cuivre", "The Copper Diving Gear", ["create:copper_backtank", "create:copper_diving_helmet"], "sequence", 1,
        "De l'air comprimé dans le dos : tu respires sous l'eau et tes outils deviennent plus forts.",
        "Compressed air on your back: you breathe underwater and your tools get stronger.")
    c.a("grappin", "La pince extensible", "The Extendo Grip", "create:extendo_grip", "scaphandre", 1,
        "Pour attraper ce qui est loin.", "To reach what is far away.")
    c.a("patates", "Le canon à pommes de terre", "The Potato Cannon", "create:potato_cannon", "scaphandre", 1,
        "Une arme absurde et pourtant efficace.", "An absurd yet effective weapon.", opt=True)
    c.a("symetrie", "Le bâton de symétrie", "The Wand of Symmetry", "create:wand_of_symmetry", "schema", 1,
        "Tout ce que tu poses d'un côté apparaît de l'autre.", "Everything you place on one side appears on the other.", opt=True)
    c.a("dos_netherite", "Le réservoir en netherite", "The Netherite Backtank", "create:netherite_backtank", "scaphandre", 2,
        "Le scaphandre qui résiste à la lave.", "The diving gear that survives lava.")
    c.a("usine", "Une vraie usine", "A Real Factory", M.t_check("Mon usine tourne toute seule", "My factory runs on its own"),
        ["bras", "assembleur", "moteur"], 3,
        "Le bruit des engrenages, le cliquetis des tapis : la musique du Soleil.",
        "The noise of gears, the clatter of belts: the music of the Sun.")
    c.a("radiance", "Radiance et acier d'ombre", "Radiance and Shadow Steel", ["create:refined_radiance", "create:shadow_steel"], "usine", 3,
        "Le composé chromatique, lancé dans le ciel ou dans le vide, devient lumière ou ombre.|Le composé chromatique devient radiance raffinée s'il est jeté près d'une forte lumière en hauteur, et acier d'ombre s'il tombe dans le vide.",
        "Chromatic compound, thrown towards the sky or into the void, becomes light or shadow.|Chromatic compound turns into refined radiance near strong light high up, and into shadow steel if it falls into the void.")
    return c


def create_extras(M):
    c = M.chap("create_extras", "soleil", "Create : extensions", "Create: Add-ons", "createbigcannons:cannon_mount",
               "Canons, radars, transmission par l'End, enchantements et blocs imitateurs : tout ce qui s'ajoute à Create.",
               "Cannons, radars, End transmission, enchanting and copycat blocks: everything that adds on to Create.", True)
    c.sec("Les grands canons", "Big Cannons")
    c.a("fonte", "La fonte", "Cast Iron", ("createbigcannons:cast_iron_ingot", 8), (), 1,
        "Du fer fondu et coulé, lourd et solide.|Create Big Cannons : ses canons se fabriquent en fonte, en bronze ou en acier.",
        "Iron melted and cast, heavy and sturdy.|Create Big Cannons: its cannons are made of cast iron, bronze or steel.")
    c.a("affut", "L'affût de canon", "The Cannon Mount", "createbigcannons:cannon_mount", "fonte", 1,
        "Le support qui oriente le canon, en hauteur comme en direction.", "The mount that aims the cannon, up and down and around.")
    c.a("tube_canon", "Chambre et tube", "Chamber and Barrel", ["createbigcannons:cast_iron_cannon_chamber", ("createbigcannons:cast_iron_cannon_barrel", 2)], "affut", 1,
        "La chambre reçoit la poudre, le tube guide le boulet.", "The chamber holds the powder, the barrel guides the shot.")
    c.a("culasse", "La culasse coulissante", "The Sliding Breech", "createbigcannons:cast_iron_sliding_breech", "tube_canon", 1,
        "Pour recharger par l'arrière, comme les vrais artilleurs.", "To reload from the back, like real gunners.")
    c.a("munitions", "Poudre et boulets", "Powder and Shot", [("createbigcannons:powder_charge", 4), ("createbigcannons:solid_shot", 4)], "affut", 1,
        "Plus de charges de poudre, plus loin part le boulet. Mais attention à l'éclatement.",
        "More powder charges, the further the shot flies. But beware of bursting.")
    c.a("obus", "L'obus explosif", "The HE Shell", ["createbigcannons:he_shell", "createbigcannons:impact_fuze"], "munitions", 2,
        "Un obus et une fusée d'impact. Boum.", "A shell and an impact fuze. Boom.")
    c.a("tir_canon", "Feu !", "Fire!", M.t_check("Mon canon a tiré", "My cannon has fired"), ["culasse", "munitions"], 3,
        "Assemble le canon sur son affût, charge-le et donne-lui un signal de redstone.",
        "Assemble the cannon on its mount, load it and give it a redstone signal.")
    c.a("acier_canon", "L'acier à canon", "Cannon Steel", ("createbigcannons:steel_ingot", 8), "tir_canon", 1,
        "Pour des canons qui supportent bien plus de poudre.", "For cannons that can take much more powder.")
    c.a("autocanon", "L'autocanon", "The Autocannon", ["createbigcannons:steel_autocannon_barrel", ("createbigcannons:autocannon_cartridge", 8)], "acier_canon", 2,
        "Un tir rapide, cartouche après cartouche.", "Rapid fire, cartridge after cartridge.")
    c.a("netheracier", "L'acier du Nether", "Nethersteel", ("createbigcannons:nethersteel_ingot", 4), "acier_canon", 2,
        "Le métal des canons les plus redoutables.", "The metal of the most fearsome cannons.", opt=True)
    c.sec("Radars", "Radars")
    c.a("radar", "Le radar", "The Radar", ["create_radar:radar_bearing", "create_radar:radar_dish_block"], (), 1,
        "Il tourne et voit tout ce qui bouge autour de ta base.|Create Radar : le roulement fait tourner l'antenne, le moniteur affiche ce qu'elle voit.",
        "It spins and sees everything that moves around your base.|Create Radar: the bearing spins the dish, the monitor shows what it sees.")
    c.a("moniteur", "Le moniteur", "The Monitor", ("create_radar:monitor", 4), "radar", 1,
        "Un écran, et ta base n'a plus de secrets.", "A screen, and your base has no more secrets.")
    c.a("jumelles", "Les jumelles", "Binoculars", "create_radar:binoculars", "radar", 1,
        "Pour voir loin, et désigner une cible.", "To see far, and mark a target.")
    c.a("tir_auto", "La conduite de tir", "The Fire Controller", "create_radar:fire_controller", ["moniteur", "tir_canon"], 2,
        "Le radar vise, le canon tire. La défense de la base devient automatique.",
        "The radar aims, the cannon fires. Base defence becomes automatic.", opt=True)
    c.sec("Transmission et enchantements", "Transmission and Enchanting")
    c.a("transmetteur", "Le transmetteur d'énergie", "The Energy Transmitter", "createendertransmission:energy_transmitter", (), 1,
        "Create Ender Transmission : l'énergie passe par l'End, sans fil.", "Create Ender Transmission: energy travels through the End, wirelessly.")
    c.a("transmetteurs", "Objets et fluides à distance", "Items and Fluids at a Distance",
        ["createendertransmission:item_transmitter", "createendertransmission:fluid_transmitter"], "transmetteur", 1,
        "Deux bases, un seul réseau.", "Two bases, one network.")
    c.a("charge", "Le chargeur de tronçons", "The Chunk Loader", "createendertransmission:chunk_loader", "transmetteur", 2,
        "Ton usine continue de tourner quand tu es loin.|Garde le nombre de chargeurs raisonnable sur un serveur.",
        "Your factory keeps running when you are far away.|Keep the number of chunk loaders reasonable on a server.")
    c.a("experience", "L'expérience liquide", "Liquid Experience", "create_enchantment_industry:experience_bucket", (), 1,
        "Create Enchantment Industry : l'expérience se met en seau.", "Create Enchantment Industry: experience goes in a bucket.")
    c.a("meule_exp", "La meule mécanique", "The Mechanical Grindstone", "create_enchantment_industry:mechanical_grindstone", "experience", 1,
        "Elle désenchante les objets et récupère leur expérience.", "It disenchants items and recovers their experience.")
    c.a("imprimante", "L'imprimante", "The Printer", "create_enchantment_industry:printer", "experience", 2,
        "Elle copie les livres enchantés, les livres écrits et les noms.", "It copies enchanted books, written books and names.")
    c.a("forgeur", "Le forgeur à blaze", "The Blaze Forger", "create_enchantment_industry:blaze_forger", "imprimante", 2,
        "Pour aller au-delà des enchantements ordinaires.", "To go beyond ordinary enchantments.", opt=True)
    c.a("lanterne", "La lanterne d'expérience", "The Experience Lantern", "create_enchantment_industry:experience_lantern", "experience", 1,
        "Elle attire l'expérience qui traîne autour d'elle.", "It draws in experience lying around it.", opt=True)
    c.sec("Construire avec style", "Building with Style")
    c.a("imitateurs", "Les blocs imitateurs", "Copycat Blocks", [("create:copycat_panel", 4), ("create:copycat_step", 4)], (), 1,
        "Ils prennent l'apparence de n'importe quel bloc.|Clic droit avec un bloc sur un bloc imitateur pour lui donner son apparence.",
        "They take on the look of any block.|Right-click a copycat block with a block to give it that look.")
    c.a("imitateurs_plus", "Encore plus d'imitateurs", "Even More Copycats", ["copycats:copycat_block", "copycats:copycat_slope", "copycats:copycat_stairs"], "imitateurs", 1,
        "Copycats+ : pentes, escaliers, poutres... Tout peut imiter tout.", "Copycats+: slopes, stairs, beams... Anything can mimic anything.")
    c.a("ciseau", "Le burin de Create", "Rechiseled: Create", "rechiseledcreate:mechanical_chisel", "imitateurs", 1,
        "Des centaines de variantes de blocs, taillées à la machine.", "Hundreds of block variants, cut by machine.", opt=True)
    c.a("teinture", "Teintures en seau", "Dye Buckets", "create_dragons_plus:blue_dye_bucket", "imitateurs", 1,
        "Create Dragons Plus : la teinture devient liquide, pour colorer en masse.", "Create Dragons Plus: dye becomes liquid, for colouring in bulk.", opt=True)
    c.a("propagateur", "Le roulement propagateur", "The Propagator Bearing", "create_interactive:propagator_bearing", "imitateurs", 1,
        "Create Interactive : les machines qui bougent deviennent des navires que tu peux arpenter.",
        "Create Interactive: moving machines become ships you can walk around on.", opt=True)
    return c


def rails(M):
    c = M.chap("rails", "soleil", "Les rails", "The Rails", "create:track_station",
               "Les trains de Create et Steam 'n' Rails : relier les bases, les colonies et les mines.",
               "Create trains and Steam 'n' Rails: linking bases, colonies and mines.")
    c.sec("La voie", "The Track")
    c.a("voie", "Une voie ferrée", "A Railway", ("create:track", 32), (), 1,
        "Des traverses, des rails, et l'horizon.|La voie se pose en ligne droite ou en courbe : vise un point au loin avec la voie en main.",
        "Sleepers, rails and the horizon.|Track is laid straight or curved: aim at a far point with the track in hand.")
    c.a("boitier", "Le boîtier ferroviaire", "Train Casing", ("create:railway_casing", 8), (), 1,
        "La base de toute locomotive.", "The base of every locomotive.")
    c.a("gare", "La gare", "The Station", "create:track_station", "voie", 1,
        "Le point de départ de chaque voyage.", "The starting point of every journey.")
    c.a("commandes", "Le poste de conduite", "Train Controls", "create:controls", "boitier", 1,
        "Assis aux commandes, tu tiens le monde au bout des rails.", "Seated at the controls, you hold the world at the end of the rails.")
    c.a("train", "Ton premier train", "Your First Train", M.t_check("Tchou tchou !", "Choo choo!"), ["gare", "commandes"], 3,
        "Assemble-le à la gare : un poste de conduite, des roues (bogies), et tout ce que tu veux dessus.",
        "Assemble it at the station: controls, wheels (bogeys), and anything you like on top.")
    c.a("aiguillage", "Les aiguillages", "Track Switches", "railways:track_switch_andesite", "voie", 1,
        "Steam 'n' Rails : un aiguillage que l'on voit et que l'on commande.", "Steam 'n' Rails: a switch you can see and control.")
    c.a("draisine", "La draisine", "The Handcar", "railways:handcar", "voie", 1,
        "Un petit véhicule à bras, pour les premières voies.", "A little hand-powered vehicle, for the first lines.", opt=True)
    c.sec("Faire circuler", "Running Trains")
    c.a("signal", "Les signaux", "Signals", ("create:track_signal", 2), "train", 1,
        "Deux trains, une seule voie : les signaux évitent la catastrophe.", "Two trains, one track: signals prevent disaster.")
    c.a("horaire", "L'horaire", "The Schedule", "create:schedule", "train", 2,
        "Ton train part et revient tout seul, à l'heure dite.", "Your train leaves and returns on its own, on time.")
    c.a("observateur", "L'observateur de voie", "The Track Observer", "create:track_observer", "signal", 1,
        "Il envoie un signal quand un train passe.", "It sends a signal when a train goes by.")
    c.a("semaphore", "Le sémaphore", "The Semaphore", "railways:semaphore", "signal", 1,
        "Le charme des vieux chemins de fer.", "The charm of old railways.", opt=True)
    c.a("conducteur", "La casquette du conducteur", "The Conductor Cap", "railways:white_conductor_cap", "horaire", 1,
        "Pose-la sur un animal : il conduira le train pour toi.", "Put it on an animal: it will drive the train for you.", opt=True)
    c.a("sifflet", "Le sifflet du conducteur", "The Conductor Whistle", "railways:conductor_whistle", "horaire", 1,
        "Un coup de sifflet, et le train vient te chercher.", "One whistle, and the train comes to fetch you.")
    c.a("attelage", "L'attelage", "The Track Coupler", "railways:track_coupler", "signal", 1,
        "Pour atteler et dételer les wagons tout seuls.", "To couple and uncouple wagons automatically.", opt=True)
    c.sec("De beaux trains", "Beautiful Trains")
    c.a("locometal", "Le locométal", "Locometal", ("railways:riveted_locometal", 16), "train", 1,
        "Des plaques rivetées, des chaudières, des fenêtres : de quoi faire une vraie locomotive.",
        "Riveted plates, boilers, windows: everything for a real locomotive.")
    c.a("peinture", "Le pichet de peinture", "The Paint Pitcher", "railways:black_paint_pitcher", "locometal", 1,
        "Repeins ton train à ta couleur.", "Repaint your train in your colour.", opt=True)
    c.a("cheminee", "La cheminée", "The Smokestack", "railways:smokestack_caboosestyle", "locometal", 1,
        "De la fumée qui monte : le train a l'air vivant.", "Rising smoke: the train looks alive.", opt=True)
    c.a("tampon", "Le heurtoir", "The Buffer Stop", "railways:buffer", "locometal", 1,
        "La fin de la ligne.", "The end of the line.", opt=True)
    c.a("reseau_ferre", "Un réseau ferré", "A Rail Network", M.t_check("Mes bases sont reliées", "My bases are linked"), ["horaire", "signal"], 3,
        "Plusieurs gares, plusieurs trains, des horaires qui s'enchaînent. Le monde rapetisse.",
        "Several stations, several trains, schedules that chain together. The world gets smaller.")
    return c


def airs(M):
    c = M.chap("airs", "soleil", "Dans les airs", "Into the Skies", "vs_eureka:oak_ship_helm",
               "Valkyrien Skies, Eureka et Clockwork : du radeau volant au grand dirigeable.",
               "Valkyrien Skies, Eureka and Clockwork: from flying raft to great airship.")
    c.sec("Premier navire", "First Ship")
    c.a("barre", "La barre du navire", "The Ship Helm", "vs_eureka:oak_ship_helm", (), 1,
        "Tout navire volant commence par une barre.|Pose-la sur ta construction : clic droit pour l'assembler en navire.",
        "Every flying ship starts with a helm.|Place it on your build: right-click to assemble it into a ship.")
    c.a("ballon", "Des ballons", "Balloons", ("vs_eureka:white_balloon", 8), "barre", 1,
        "Plus il y a de ballons, plus ça monte.", "The more balloons, the higher it goes.")
    c.a("moteur", "Le moteur", "The Engine", "vs_eureka:engine", "barre", 1,
        "Il avance au charbon. Le vent n'a qu'à bien se tenir.", "It runs on coal. The wind had better hold on.")
    c.a("ancre", "L'ancre", "The Anchor", "vs_eureka:anchor", "barre", 1,
        "Pour rester bien sagement en place à quai.", "To stay nicely in place at the dock.")
    c.a("flotteur", "Flotteurs et lest", "Floaters and Ballast", ["vs_eureka:floater", "vs_eureka:ballast"], "ballon", 1,
        "Pour flotter sur l'eau et rester bien droit.", "To float on water and stay upright.")
    c.a("envol", "Premier envol", "First Flight", M.t_check("Je vole !", "I'm flying!"), ["ballon", "moteur"], 3,
        "Le sol s'éloigne, les nuages approchent. Le Soleil n'a jamais été si proche.|Garde ton navire petit au début : moins de blocs, moins de lag.",
        "The ground drops away, the clouds draw near. The Sun has never been so close.|Keep your ship small at first: fewer blocks, less lag.")
    c.sec("Clockwork", "Clockwork")
    c.a("clockwork", "La physique de Clockwork", "Clockwork Physics", "vs_clockwork:physics_infuser", "envol", 2,
        "Clockwork ajoute des ailes, des hélices et des mécanismes pour les grands navires.",
        "Clockwork adds wings, propellers and mechanisms for big ships.")
    c.a("aile", "Des ailes", "Wings", ("vs_clockwork:wing", 4), "clockwork", 1,
        "Pour planer au lieu de flotter.", "To glide instead of float.")
    c.a("helice", "L'hélice", "The Propeller", ["vs_clockwork:brass_propeller_bearing", ("vs_clockwork:propeller_blade", 4)], "clockwork", 1,
        "La rotation de Create devient poussée.", "Create rotation becomes thrust.")
    c.a("volets", "Les volets", "Flaps", ["vs_clockwork:andesite_flap_bearing", ("vs_clockwork:flap", 2)], "aile", 1,
        "Pour tourner, monter et descendre.", "To turn, climb and dive.")
    c.a("gaz", "Le gaz chaud", "Hot Gas", ["vs_clockwork:gas_heater", ("vs_clockwork:balloon_casing", 8)], "clockwork", 1,
        "Un ballon rempli de gaz chaud porte bien plus lourd.", "A balloon full of hot gas carries much more weight.")
    c.a("gyroscope", "Le gyroscope", "The Gyro", "vs_clockwork:gyro", "helice", 1,
        "Il garde ton navire bien droit, même dans la tempête.", "It keeps your ship level, even in a storm.")
    c.a("siege", "Le siège de commande", "The Command Seat", "vs_clockwork:command_seat", "helice", 1,
        "Le pilote s'assoit, et le navire obéit.", "The pilot sits, and the ship obeys.")
    c.a("aeronaute", "La tenue d'aéronaute", "The Aeronaut Outfit", ["vs_clockwork:aeronaut_goggles", "vs_clockwork:aeronaut_jacket"], "siege", 1,
        "Des lunettes et un blouson de cuir : il faut le style qui va avec.", "Goggles and a leather jacket: you need the style to match.", opt=True)
    c.a("wanderlite", "La wanderlite", "Wanderlite", ("vs_clockwork:wanderlite_crystal", 4), "clockwork", 1,
        "Un cristal qui défie la gravité.", "A crystal that defies gravity.", opt=True)
    c.a("dirigeable", "Le grand dirigeable", "The Great Airship", M.t_check("Mon dirigeable est prêt", "My airship is ready"), ["aile", "ancre"], 3,
        "Une maison qui vole. La liberté absolue.", "A flying house. Absolute freedom.")
    c.sec("Instruments", "Instruments")
    c.a("jauges", "Les jauges de vol", "Flight Gauges", ["valkyrien_logistics:position_gauge", "valkyrien_logistics:linear_velocity_gauge"], "envol", 1,
        "Position, vitesse : un vrai tableau de bord.", "Position, speed: a real dashboard.", opt=True)
    c.a("altimetre", "L'altimètre", "The Altimeter", "vs_clockwork:alt_meter", "envol", 1,
        "Pour savoir à quelle hauteur tu voles.", "To know how high you fly.", opt=True)
    c.a("charge_navire", "Le chargeur de navire", "The Ship Chunk Loader", "vschunkloader:chunk_loader", "dirigeable", 2,
        "Ton navire continue d'exister quand tu t'éloignes.", "Your ship keeps existing when you move away.", opt=True)
    return c
