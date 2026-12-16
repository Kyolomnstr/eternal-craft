"""Voie du Soleil : l'industrie (Mekanism, Immersive Engineering, PneumaticCraft, Ad Astra).
Les cles des quetes de la 0.6.0 sont gardees (memes taches, meme ordre). Voir quetes.py pour l'API."""


def mekanism(M):
    c = M.chap("mekanism", "soleil_industrie", "Mekanism", "Mekanism", "mekanism:metallurgic_infuser",
               "Minerais multipliés, chimie, énergie, téléportation et réacteurs : la grande machine du Soleil.",
               "Multiplied ores, chemistry, power, teleportation and reactors: the Sun's great machine.")
    c.sec("Les bases", "The Basics")
    c.a("osmium", "L'osmium", "Osmium", ("mekanism:ingot_osmium", 8), (), 1,
        "Un métal bleuté, la base de tout Mekanism.|On le trouve sous terre, comme le fer.",
        "A bluish metal, the base of all of Mekanism.|It is found underground, like iron.")
    c.a("infuseur", "L'infuseur métallurgique", "The Metallurgic Infuser", "mekanism:metallurgic_infuser", "osmium", 2,
        "La machine qui fabrique les alliages de Mekanism. Tout commence ici.",
        "The machine that makes Mekanism's alloys. Everything starts here.")
    c.a("acier", "L'acier", "Steel", ("mekanism:ingot_steel", 8), "infuseur", 1,
        "Du fer et du charbon infusés ensemble.", "Iron and coal infused together.")
    c.a("boitier", "Le boîtier en acier", "Steel Casing", "mekanism:steel_casing", "acier", 1,
        "Le cœur de chaque machine de Mekanism.", "The heart of every Mekanism machine.")
    c.a("circuit", "Le circuit de base", "The Basic Control Circuit", ("mekanism:basic_control_circuit", 4), "infuseur", 1,
        "Un peu d'osmium, un peu de redstone.", "A little osmium, a little redstone.")
    c.a("alliages", "Les alliages", "Alloys", [("mekanism:alloy_infused", 4), ("mekanism:alloy_reinforced", 2)], "infuseur", 1,
        "Infusé, renforcé, puis atomique : chaque palier de machine a le sien.",
        "Infused, reinforced, then atomic: each machine tier has its own.")
    c.a("configurateur", "Le configurateur", "The Configurator", "mekanism:configurator", "boitier", 0,
        "Chaque face d'une machine peut entrer ou sortir.|Clic droit avec le configurateur pour choisir le rôle de chaque face, ou ouvre l'onglet de configuration dans la machine.",
        "Every side of a machine can be an input or an output.|Right-click with the configurator to choose each side's role, or open the configuration tab in the machine.")
    c.a("concasseur", "Le concasseur", "The Crusher", "mekanism:crusher", "boitier", 1,
        "Pour broyer, réduire, recycler.", "To crush, reduce, recycle.")
    c.a("four", "Le four électrique", "The Energized Smelter", "mekanism:energized_smelter", "boitier", 1,
        "Un four qui ne demande pas de charbon.", "A furnace that needs no coal.")
    c.sec("L'énergie", "Power")
    c.a("generateur", "Le générateur de chaleur", "The Heat Generator", "mekanismgenerators:heat_generator", "boitier", 1,
        "De la lave ou du bois, et voilà de l'énergie.", "Lava or wood, and there's power.")
    c.a("cable", "Les câbles universels", "Universal Cables", ("mekanism:basic_universal_cable", 16), "generateur", 1,
        "L'énergie voyage de machine en machine.", "Power travels from machine to machine.")
    c.a("cube", "Le cube d'énergie", "The Energy Cube", "mekanism:basic_energy_cube", "cable", 1,
        "Pour stocker l'énergie de la journée.", "To store the day's power.")
    c.a("solaire", "Le panneau solaire", "The Solar Generator", "mekanismgenerators:solar_generator", "generateur", 1,
        "L'énergie du Soleil, littéralement.", "The power of the Sun, literally.")
    c.a("eolienne", "L'éolienne", "The Wind Generator", "mekanismgenerators:wind_generator", "solaire", 1,
        "Plus elle est haute, plus elle tourne.", "The higher it stands, the more it spins.")
    c.a("bio", "Le générateur bio", "The Bio-Generator", "mekanismgenerators:bio_generator", "generateur", 1,
        "Des graines et des plantes broyées deviennent du carburant.", "Crushed seeds and plants become fuel.", opt=True)
    c.a("induction", "La matrice d'induction", "The Induction Matrix",
        [("mekanism:induction_casing", 16), "mekanism:induction_port", "mekanism:basic_induction_cell", "mekanism:basic_induction_provider"], "cube", 2,
        "Une batterie géante, à construire bloc par bloc.|Un cube creux de boîtiers, avec des cellules et des fournisseurs à l'intérieur.",
        "A giant battery, built block by block.|A hollow cube of casings, with cells and providers inside.")
    c.sec("Multiplier les minerais", "Multiplying Ores")
    c.a("enrichissement", "La chambre d'enrichissement", "The Enrichment Chamber", "mekanism:enrichment_chamber", ["boitier", "circuit"], 2,
        "Un minerai, deux lingots. Le premier pas vers la multiplication.", "One ore, two ingots. The first step towards multiplication.")
    c.a("purification", "La chambre de purification", "The Purification Chamber", "mekanism:purification_chamber", "enrichissement", 2,
        "Avec de l'oxygène, un minerai donne trois lingots.", "With oxygen, one ore gives three ingots.")
    c.a("circuit_avance", "Le circuit avancé", "The Advanced Control Circuit", ("mekanism:advanced_control_circuit", 4), "circuit", 1,
        "Le palier suivant.", "The next tier.")
    c.a("circuit_elite", "Le circuit d'élite", "The Elite Control Circuit", ("mekanism:elite_control_circuit", 2), "circuit_avance", 2,
        "Toujours plus haut.", "Ever higher.")
    c.a("circuit_ultime", "Le circuit ultime", "The Ultimate Control Circuit", "mekanism:ultimate_control_circuit", "circuit_elite", 3,
        "Le cerveau des machines les plus puissantes.", "The brain of the most powerful machines.")
    c.a("ameliorations", "Les améliorations", "Upgrades", ["mekanism:upgrade_speed", "mekanism:upgrade_energy"], "circuit_avance", 1,
        "Plus vite, ou moins gourmand : chaque machine accepte des améliorations.",
        "Faster, or less power-hungry: every machine accepts upgrades.")
    c.a("injection", "La chambre d'injection chimique", "The Chemical Injection Chamber", "mekanism:chemical_injection_chamber",
        ["purification", "circuit_avance"], 2,
        "Quatre lingots par minerai. Les mineurs pleurent de joie.", "Four ingots per ore. Miners weep with joy.")
    c.a("dissolution", "La chaîne complète", "The Full Chain", ["mekanism:chemical_dissolution_chamber", "mekanism:chemical_washer",
                                                             "mekanism:chemical_crystallizer"], "injection", 3,
        "Cinq lingots par minerai. Le sommet du traitement des minerais.", "Five ingots per ore. The peak of ore processing.")
    c.a("usine", "Les usines de Mekanism", "Mekanism Factories", ["mekanism:basic_enriching_factory", "mekanism:basic_tier_installer"], "enrichissement", 2,
        "Trois objets à la fois, puis cinq, puis sept, puis neuf.|L'installateur de palier transforme une machine posée en usine sans la casser.",
        "Three items at once, then five, then seven, then nine.|The tier installer turns a placed machine into a factory without breaking it.")
    c.a("scie", "La scierie de précision", "The Precision Sawmill", "mekanism:precision_sawmill", "boitier", 1,
        "Plus de planches par bûche, et de la sciure en prime.", "More planks per log, and sawdust as a bonus.", opt=True)
    c.sec("La chimie", "Chemistry")
    c.a("separateur", "Le séparateur électrolytique", "The Electrolytic Separator", "mekanism:electrolytic_separator", "circuit_avance", 2,
        "L'eau devient hydrogène et oxygène. Deux gaz, mille usages.", "Water becomes hydrogen and oxygen. Two gases, a thousand uses.")
    c.a("gaz", "Le générateur à gaz", "The Gas-Burning Generator", "mekanismgenerators:gas_burning_generator", "separateur", 2,
        "L'éthylène ou l'hydrogène brûlent, l'énergie coule à flots.", "Ethylene or hydrogen burn, and power flows freely.")
    c.a("condensateur", "Le condensentrateur rotatif", "The Rotary Condensentrator", "mekanism:rotary_condensentrator", "separateur", 1,
        "Un gaz devient liquide, un liquide devient gaz.", "A gas becomes a liquid, a liquid becomes a gas.")
    c.a("evaporation", "L'évaporation thermique", "Thermal Evaporation",
        ["mekanism:thermal_evaporation_controller", ("mekanism:thermal_evaporation_block", 16), "mekanism:thermal_evaporation_valve"], "separateur", 2,
        "Une tour qui chauffe l'eau de mer : saumure, puis lithium.", "A tower that heats seawater: brine, then lithium.")
    c.a("reaction", "La chambre de réaction sous pression", "The Pressurized Reaction Chamber", "mekanism:pressurized_reaction_chamber", "separateur", 2,
        "Solide, liquide et gaz réagissent ensemble. Le PEHD en sort.", "Solid, liquid and gas react together. HDPE comes out.")
    c.a("pehd", "Le PEHD", "HDPE", ("mekanism:hdpe_sheet", 8), "reaction", 1,
        "Le plastique de Mekanism, pour les machines les plus fines.", "Mekanism's plastic, for the finest machines.")
    c.a("infuseur_chimique", "L'infuseur chimique", "The Chemical Infuser", "mekanism:chemical_infuser", "separateur", 1,
        "Deux gaz en entrent, un nouveau gaz en sort.", "Two gases go in, a new gas comes out.")
    c.sec("Transporter", "Transport")
    c.a("transporteur", "Le transporteur logistique", "The Logistical Transporter", ("mekanism:basic_logistical_transporter", 16), "circuit", 1,
        "Des tubes qui transportent les objets, en couleurs si tu veux.", "Tubes that carry items, in colours if you like.")
    c.a("tuyaux", "Tuyaux et tubes sous pression", "Pipes and Pressurized Tubes",
        [("mekanism:basic_mechanical_pipe", 8), ("mekanism:basic_pressurized_tube", 8)], "transporteur", 1,
        "Les liquides dans les uns, les gaz dans les autres.", "Liquids in some, gases in the others.")
    c.a("trieur", "Le trieur logistique", "The Logistical Sorter", "mekanism:logistical_sorter", "transporteur", 1,
        "Il envoie chaque objet là où il doit aller.", "It sends each item where it belongs.")
    c.a("teleporteur", "Le téléporteur", "The Teleporter", ["mekanism:teleporter", ("mekanism:teleporter_frame", 9)], "circuit_elite", 2,
        "Un cadre, un portail, et tu es ailleurs.", "A frame, a portal, and you are elsewhere.")
    c.a("teleporteur_portable", "Le téléporteur portable", "The Portable Teleporter", "mekanism:portable_teleporter", "teleporteur", 1,
        "Le téléporteur dans ta poche.", "The teleporter in your pocket.")
    c.a("enchevetreur", "L'enchevêtreur quantique", "The Quantum Entangloporter", "mekanism:quantum_entangloporter", "teleporteur", 2,
        "Objets, liquides, gaz et énergie, partagés à travers les dimensions.", "Items, liquids, gases and power, shared across dimensions.")
    c.a("qio", "Le QIO", "The QIO", ["mekanism:qio_drive_array", ("mekanism:qio_drive_base", 2), "mekanism:qio_dashboard"], "pehd", 2,
        "Le stockage numérique de Mekanism : des disques, une baie, un tableau de bord.",
        "Mekanism's digital storage: drives, an array, a dashboard.")
    c.sec("Équipement", "Equipment")
    c.a("disassembleur", "Le désassembleur atomique", "The Atomic Disassembler", "mekanism:atomic_disassembler", "circuit_avance", 2,
        "Une pioche, une hache, une pelle et une épée en un seul outil électrique.",
        "A pickaxe, an axe, a shovel and a sword in one electric tool.")
    c.a("jetpack", "Le jetpack", "The Jetpack", "mekanism:jetpack", "circuit_avance", 2,
        "Rempli d'hydrogène, il t'emmène dans les airs.", "Filled with hydrogen, it takes you into the air.")
    c.a("course", "Les chaussures de course", "Free Runners", "mekanism:free_runners", "circuit_avance", 1,
        "Plus de dégâts de chute, et tu montes les marches sans sauter.", "No more fall damage, and you step up blocks without jumping.")
    c.a("plongee", "L'équipement de plongée", "Scuba Gear", ["mekanism:scuba_mask", "mekanism:scuba_tank"], "separateur", 1,
        "De l'oxygène en bouteille pour explorer les fonds.", "Bottled oxygen to explore the depths.", opt=True)
    c.a("hazmat", "La combinaison anti-radiations", "The Hazmat Suit",
        ["mekanism:hazmat_mask", "mekanism:hazmat_gown", "mekanism:hazmat_pants", "mekanism:hazmat_boots"], "circuit_elite", 1,
        "Avant de toucher au nucléaire, protège-toi.", "Before touching nuclear, protect yourself.")
    c.a("robit", "Le Robit", "The Robit", "mekanism:robit", "circuit_avance", 1,
        "Un petit robot qui te suit, ramasse les objets et cuit ta nourriture.", "A little robot that follows you, picks up items and cooks your food.", opt=True)
    c.a("outils_osmium", "Les outils de Mekanism", "Mekanism Tools", ["mekanismtools:osmium_paxel", "mekanismtools:refined_obsidian_sword"], "acier", 1,
        "Mekanism Tools : des outils en osmium, en bronze, en obsidienne raffinée...", "Mekanism Tools: tools of osmium, bronze, refined obsidian...", opt=True)
    c.a("additions", "Mekanism Additions", "Mekanism Additions", ["mekanismadditions:walkie_talkie", ("mekanismadditions:white_glow_panel", 4)], "circuit", 1,
        "Talkie-walkie pour jouer entre amis, panneaux lumineux, ballons...", "Walkie-talkie for playing with friends, glow panels, balloons...", opt=True)
    c.a("mineur", "Le mineur numérique", "The Digital Miner", "mekanism:digital_miner", ["dissolution", "cube"], 3,
        "Il creuse un immense trou à ta place, et ne garde que ce que tu veux.",
        "It digs a huge hole for you, and keeps only what you want.")
    c.a("station", "La station de modification", "The Modification Station", ["mekanism:modification_station", "mekanism:module_base"], "circuit_ultime", 2,
        "Pour ajouter des modules à la MekaSuit et au Meka-outil.", "To add modules to the MekaSuit and Meka-Tool.")
    c.a("meka_outil", "Le Meka-outil", "The Meka-Tool", "mekanism:meka_tool", "station", 2,
        "Un seul outil qui fait tout, et qu'on améliore sans fin.", "One tool that does everything, and upgrades without end.")
    c.a("mekasuit", "La MekaSuit", "The MekaSuit", ["mekanism:mekasuit_helmet", "mekanism:mekasuit_bodyarmor",
                                                    "mekanism:mekasuit_pants", "mekanism:mekasuit_boots"], ["circuit_ultime", "jetpack"], 4,
        "L'armure la plus avancée de Mekanism. Avec elle, plus rien ne t'arrête.",
        "Mekanism's most advanced armour. With it, nothing stops you.")
    c.sec("Réacteurs", "Reactors")
    c.a("turbine", "La turbine industrielle", "The Industrial Turbine",
        [("mekanismgenerators:turbine_casing", 16), "mekanismgenerators:turbine_rotor", ("mekanismgenerators:turbine_blade", 4),
         "mekanismgenerators:rotational_complex", "mekanismgenerators:electromagnetic_coil"], "induction", 2,
        "La vapeur fait tourner les pales, les pales font de l'énergie. Beaucoup d'énergie.",
        "Steam turns the blades, the blades make power. A lot of power.")
    c.a("chaudiere", "La chaudière thermoélectrique", "The Thermoelectric Boiler", [("mekanism:boiler_casing", 16), "mekanism:boiler_valve"], "turbine", 1,
        "Pour produire la vapeur des grandes turbines.", "To make steam for the big turbines.", opt=True)
    c.a("fission", "Le réacteur à fission", "The Fission Reactor",
        [("mekanismgenerators:fission_reactor_casing", 16), "mekanismgenerators:fission_fuel_assembly", "mekanismgenerators:control_rod_assembly",
         "mekanismgenerators:fission_reactor_port"], ["hazmat", "turbine"], 3,
        "Une puissance immense, et un danger à la hauteur.|Surveille toujours la température et les déchets : un réacteur qui surchauffe explose.",
        "Immense power, and danger to match.|Always watch the temperature and the waste: an overheating reactor explodes.")
    c.a("centrifugeuse", "La centrifugeuse isotopique", "The Isotopic Centrifuge", "mekanism:isotopic_centrifuge", "fission", 1,
        "Pour retraiter les déchets nucléaires.", "To reprocess nuclear waste.")
    c.a("sps", "L'anneau de supercritique", "The Supercritical Phase Shifter", [("mekanism:sps_casing", 16), "mekanism:sps_port"], "centrifugeuse", 2,
        "Le polonium devient antimatière. Lentement. Très lentement.", "Polonium becomes antimatter. Slowly. Very slowly.")
    c.a("antimatiere", "L'antimatière", "Antimatter", "mekanism:pellet_antimatter", "sps", 3,
        "Une boulette de rien qui pèse plus que tout.", "A pellet of nothing that weighs more than everything.")
    c.a("fusion", "Le réacteur à fusion", "The Fusion Reactor",
        ["mekanismgenerators:fusion_reactor_controller", ("mekanismgenerators:fusion_reactor_frame", 16), "mekanismgenerators:laser_focus_matrix"], "fission", 3,
        "Un petit soleil, enfermé dans une boîte. La Voie du Soleil au sens propre.",
        "A little sun, locked in a box. The Path of the Sun in the literal sense.")
    c.a("nucleosynthetiseur", "Le nucléosynthétiseur antiprotonique", "The Antiprotonic Nucleosynthesizer", "mekanism:antiprotonic_nucleosynthesizer",
        "antimatiere", 2,
        "Il transforme la matière elle-même, atome par atome.", "It transforms matter itself, atom by atom.", opt=True)
    return c


def immersive(M):
    c = M.chap("immersive", "soleil_industrie", "Immersive Engineering", "Immersive Engineering", "immersiveengineering:hammer",
               "De grandes machines à plusieurs blocs, au charme industriel.",
               "Big multiblock machines, with industrial charm.", True)
    c.sec("L'atelier", "The Workshop")
    c.a("marteau", "Le marteau d'ingénieur", "The Engineer's Hammer", "immersiveengineering:hammer", (), 1,
        "L'outil qui assemble les grandes machines.|Construis la structure, puis frappe le bloc central avec le marteau.",
        "The tool that assembles big machines.|Build the structure, then hit the central block with the hammer.")
    c.a("manuel", "Le manuel de l'ingénieur", "The Engineer's Manual", "immersiveengineering:manual", (), 1,
        "Toutes les structures y sont dessinées.", "Every structure is drawn in it.")
    c.a("four_coke", "Le four à coke", "The Coke Oven", ("immersiveengineering:cokebrick", 27), "marteau", 1,
        "27 briques pour un four qui cuit le charbon.", "27 bricks for an oven that bakes coal.")
    c.a("coke", "Le coke et la créosote", "Coke and Creosote", ("immersiveengineering:coal_coke", 16), "four_coke", 1,
        "Un charbon plus pur, et une huile qui sent fort.", "A purer coal, and an oil that smells strong.")
    c.a("bois_traite", "Le bois traité", "Treated Wood", ("immersiveengineering:treated_wood_horizontal", 16), "coke", 1,
        "Des planches imprégnées de créosote. Indestructibles ou presque.", "Planks soaked in creosote. Nearly indestructible.")
    c.a("haut_fourneau", "Le haut-fourneau", "The Blast Furnace", ("immersiveengineering:blastbrick", 27), "coke", 1,
        "Il transforme le fer en acier.", "It turns iron into steel.")
    c.a("acier", "L'acier", "Steel", ("immersiveengineering:ingot_steel", 8), "haut_fourneau", 2,
        "La base de toute l'ingénierie.", "The base of all engineering.")
    c.a("fondeur", "Le four à alliages", "The Alloy Kiln", ("immersiveengineering:alloybrick", 8), "marteau", 1,
        "Pour le bronze, l'électrum et le constantan.", "For bronze, electrum and constantan.")
    c.a("chanvre", "Le chanvre industriel", "Industrial Hemp", ("immersiveengineering:hemp_fiber", 16), "manuel", 1,
        "Une plante haute qui donne des fibres, puis des cordes et du tissu.|Les graines tombent parfois des hautes herbes.",
        "A tall plant that gives fibres, then rope and fabric.|Seeds sometimes drop from tall grass.")
    c.a("etabli", "L'établi de l'ingénieur", "The Engineer's Workbench", "immersiveengineering:workbench", "acier", 1,
        "Pour fabriquer les outils et les armes.", "To make tools and weapons.")
    c.a("etabli_circuits", "La table à circuits", "The Circuit Table", "immersiveengineering:circuit_table", "etabli", 1,
        "Pour dessiner des circuits logiques.", "To design logic circuits.", opt=True)
    c.sec("L'électricité", "Electricity")
    c.a("moulin", "Moulin à vent et roue à eau", "Windmill and Water Wheel", ["immersiveengineering:windmill", "immersiveengineering:watermill"], "bois_traite", 1,
        "La nature produit l'énergie, la dynamo la transforme.", "Nature makes the power, the dynamo converts it.")
    c.a("dynamo", "La dynamo", "The Kinetic Dynamo", "immersiveengineering:dynamo", "moulin", 1,
        "La rotation devient électricité.", "Rotation becomes electricity.")
    c.a("fils", "Les fils de cuivre", "Copper Wire", ("immersiveengineering:wirecoil_copper", 4), "dynamo", 1,
        "Des câbles suspendus entre des connecteurs. Comme dans les vieux villages.",
        "Cables hung between connectors. Like in old villages.")
    c.a("condensateur", "Le condensateur", "The Capacitor", "immersiveengineering:capacitor_lv", "fils", 1,
        "De l'énergie en réserve.", "Power in reserve.")
    c.a("electrum", "Fils d'électrum et transformateur", "Electrum Wire and Transformer",
        [("immersiveengineering:wirecoil_electrum", 4), "immersiveengineering:transformer"], "condensateur", 1,
        "Pour transporter plus d'énergie, plus loin.", "To carry more power, further.")
    c.a("haute_tension", "La haute tension", "High Voltage", [("immersiveengineering:wirecoil_steel", 4), "immersiveengineering:capacitor_hv"], "electrum", 2,
        "Des pylônes d'acier à travers le paysage.", "Steel pylons across the landscape.")
    c.a("thermo", "Le générateur thermoélectrique", "The Thermoelectric Generator", "immersiveengineering:thermoelectric_generator", "dynamo", 1,
        "Chaud d'un côté, froid de l'autre : de l'énergie au milieu.", "Hot on one side, cold on the other: power in the middle.", opt=True)
    c.a("lumiere", "Lanternes et projecteurs", "Lanterns and Floodlights", ["immersiveengineering:electric_lantern", "immersiveengineering:floodlight"], "fils", 1,
        "De la lumière électrique, pour une base qui ne dort jamais.", "Electric light, for a base that never sleeps.", opt=True)
    c.sec("Les grandes machines", "The Big Machines")
    c.a("ingenierie", "Les blocs d'ingénierie", "Engineering Blocks", ["immersiveengineering:light_engineering", "immersiveengineering:heavy_engineering"],
        "acier", 2, "Les pièces des grandes machines : broyeur, presse, raffinerie...", "The parts of the big machines: crusher, press, refinery...")
    c.a("presse", "La presse métallique", "The Metal Press", ["immersiveengineering:metal_press", "immersiveengineering:mold_plate"], "ingenierie", 1,
        "Une presse et un moule : plaques, tiges, engrenages.", "A press and a mould: plates, rods, gears.")
    c.a("broyeur", "Le broyeur", "The Crusher", "immersiveengineering:crusher", "ingenierie", 1,
        "Un minerai broyé donne deux poussières.", "A crushed ore gives two dusts.")
    c.a("haut_fourneau_avance", "Le haut-fourneau amélioré", "The Improved Blast Furnace",
        [("immersiveengineering:blastbrick_reinforced", 27), "immersiveengineering:blastfurnace_preheater"], "acier", 1,
        "Plus rapide, avec des préchauffeurs.", "Faster, with preheaters.")
    c.a("scierie", "La scierie", "The Sawmill", "immersiveengineering:sawmill", "ingenierie", 1,
        "Des planches et de la sciure, à la chaîne.", "Planks and sawdust, on the line.", opt=True)
    c.a("diesel", "Le biodiesel", "Biodiesel", ["immersiveengineering:squeezer", "immersiveengineering:fermenter", "immersiveengineering:refinery"], "ingenierie", 2,
        "Presser les graines, fermenter les plantes, raffiner le tout.", "Squeeze seeds, ferment plants, refine the lot.")
    c.a("generateur_diesel", "Le générateur diesel", "The Diesel Generator", "immersiveengineering:diesel_generator", "diesel", 2,
        "Un moteur énorme qui gronde et alimente toute une base.", "A huge rumbling engine that powers a whole base.")
    c.a("arc", "Le four à arc", "The Arc Furnace", ["immersiveengineering:arc_furnace", ("immersiveengineering:graphite_electrode", 3)], "haute_tension", 2,
        "Des électrodes de graphite et un arc électrique : le recyclage ultime.", "Graphite electrodes and an electric arc: the ultimate recycling.")
    c.a("excavatrice", "L'excavatrice", "The Excavator", ["immersiveengineering:excavator", "immersiveengineering:bucket_wheel"], "haute_tension", 2,
        "Une roue à godets géante qui creuse les filons cachés.|Utilise d'abord la foreuse à échantillons pour trouver un filon.",
        "A giant bucket wheel that digs hidden veins.|Use the core sample drill first to find a vein.")
    c.a("echantillon", "La foreuse à échantillons", "The Core Sample Drill", "immersiveengineering:sample_drill", "ingenierie", 1,
        "Elle te dit quel filon dort sous tes pieds.", "It tells you which vein sleeps beneath your feet.")
    c.a("cloche", "La cloche de jardin", "The Garden Cloche", "immersiveengineering:cloche", "condensateur", 1,
        "Une serre en verre pour faire pousser une plante sans fin.", "A glass greenhouse to grow a plant endlessly.")
    c.a("embouteilleuse", "La machine à embouteiller", "The Bottling Machine", "immersiveengineering:bottling_machine", "ingenierie", 1,
        "Elle remplit les récipients sur un convoyeur.", "It fills containers on a conveyor.", opt=True)
    c.a("grande_machine", "Une grande machine", "A Big Machine", M.t_check("Ma machine tourne", "My machine is running"), ["ingenierie", "condensateur"], 3,
        "Broyeur, presse métallique ou excavatrice : construis-en une et regarde-la s'animer.",
        "Crusher, metal press or excavator: build one and watch it come alive.")
    c.sec("Outils et défense", "Tools and Defence")
    c.a("convoyeur", "Les convoyeurs", "Conveyors", ("immersiveengineering:conveyor_basic", 8), "acier", 1,
        "Le tapis roulant de l'ingénieur.", "The engineer's conveyor belt.")
    c.a("foreuse", "La foreuse", "The Mining Drill", ["immersiveengineering:drill", "immersiveengineering:drillhead_steel"], "etabli", 2,
        "Une perceuse à moteur diesel qui creuse 3x3.", "A diesel-powered drill that digs 3x3.")
    c.a("scie_circulaire", "La scie circulaire", "The Buzzsaw", "immersiveengineering:buzzsaw", "foreuse", 1,
        "Pour abattre des arbres entiers.", "To fell whole trees.", opt=True)
    c.a("revolver", "Le revolver", "The Revolver", "immersiveengineering:revolver", "etabli", 2,
        "Six coups, et beaucoup de style.", "Six shots, and a lot of style.", opt=True)
    c.a("grappin", "Le skyhook", "The Skyhook", "immersiveengineering:skyhook", "haute_tension", 1,
        "Glisse le long des fils comme sur une tyrolienne.", "Slide along wires like on a zip line.")
    c.a("tesla", "La bobine Tesla", "The Tesla Coil", "immersiveengineering:tesla_coil", "haute_tension", 2,
        "Une défense électrique qui frappe les monstres qui approchent.", "An electric defence that strikes approaching monsters.")
    c.a("tourelle", "La tourelle", "The Turret", "immersiveengineering:turret_gun", "revolver", 2,
        "Elle garde la base pendant que tu dors.", "It guards the base while you sleep.", opt=True)
    c.a("railgun", "Le canon électrique", "The Railgun", "immersiveengineering:railgun", "haute_tension", 3,
        "L'arme la plus puissante de l'ingénieur, alimentée par des condensateurs.", "The engineer's most powerful weapon, powered by capacitors.")
    c.a("armure_acier", "L'armure en acier", "Steel Armour",
        ["immersiveengineering:armor_steel_helmet", "immersiveengineering:armor_steel_chestplate",
         "immersiveengineering:armor_steel_leggings", "immersiveengineering:armor_steel_boots"], "etabli", 1,
        "Plus solide que le fer, et on peut y ajouter des améliorations.", "Stronger than iron, and it takes upgrades.", opt=True)
    return c


def pneumaticcraft(M):
    c = M.chap("pneumaticcraft", "soleil_industrie", "PneumaticCraft", "PneumaticCraft", "pneumaticcraft:pressure_tube",
               "La puissance de l'air comprimé : tubes, chambres de pression, pétrole, armure et drones.",
               "The power of compressed air: tubes, pressure chambers, oil, armour and drones.", True)
    c.sec("L'air comprimé", "Compressed Air")
    c.a("fer_comprime", "Le fer comprimé", "Compressed Iron", ("pneumaticcraft:ingot_iron_compressed", 8), (), 1,
        "Fais exploser du fer avec de la TNT. Oui, vraiment.|Jette des lingots au sol et fais exploser de la TNT à côté.",
        "Blow up iron with TNT. Yes, really.|Throw ingots on the ground and blow up TNT next to them.")
    c.a("compresseur", "Le compresseur à air", "The Air Compressor", "pneumaticcraft:air_compressor", "fer_comprime", 1,
        "Il brûle du combustible et comprime l'air.", "It burns fuel and compresses air.")
    c.a("tube", "Les tubes de pression", "Pressure Tubes", ("pneumaticcraft:pressure_tube", 16), "compresseur", 1,
        "L'air circule, la pression monte.", "The air flows, the pressure rises.")
    c.a("jauge", "Le manomètre", "The Manometer", "pneumaticcraft:manometer", "tube", 1,
        "Pour ne jamais dépasser la pression de rupture.", "To never go past bursting pressure.")
    c.a("cle", "La clé pneumatique", "The Pneumatic Wrench", "pneumaticcraft:pneumatic_wrench", "tube", 1,
        "Tourner et démonter les machines et les tubes.", "Rotate and dismantle machines and tubes.")
    c.a("tube_avance", "Les tubes renforcés", "Reinforced Tubes", ("pneumaticcraft:reinforced_pressure_tube", 8), "tube", 1,
        "Pour les pressions plus élevées.", "For higher pressures.")
    c.a("compresseur_avance", "Le compresseur avancé", "The Advanced Air Compressor", "pneumaticcraft:advanced_air_compressor", "tube_avance", 2,
        "Plus de pression, et il faut le refroidir.", "More pressure, and it needs cooling.")
    c.a("chaleur", "Chaleur et refroidissement", "Heat and Cooling", ["pneumaticcraft:heat_sink", "pneumaticcraft:vortex_tube"], "compresseur_avance", 1,
        "Certaines machines veulent du chaud, d'autres du froid.", "Some machines want heat, others want cold.")
    c.sec("La chambre de pression", "The Pressure Chamber")
    c.a("chambre", "La chambre de pression", "The Pressure Chamber", [("pneumaticcraft:pressure_chamber_wall", 20), "pneumaticcraft:pressure_chamber_valve"],
        "tube", 2, "Sous pression, les objets se transforment.", "Under pressure, items transform.")
    c.a("interface", "L'interface de la chambre", "The Chamber Interface", ("pneumaticcraft:pressure_chamber_interface", 2), "chambre", 1,
        "Pour faire entrer et sortir les objets sans ouvrir la chambre.", "To get items in and out without opening the chamber.")
    c.a("plastique", "Le plastique", "Plastic", ("pneumaticcraft:plastic", 8), "chambre", 1,
        "Le matériau de toute l'électronique.", "The material of all electronics.")
    c.a("gravure", "La gravure à l'acide", "Acid Etching", ["pneumaticcraft:uv_light_box", "pneumaticcraft:etching_tank"], "plastique", 1,
        "La lumière ultraviolette dessine le circuit, l'acide le grave.", "Ultraviolet light draws the circuit, acid etches it.")
    c.a("circuit", "Le circuit imprimé", "The Printed Circuit Board", "pneumaticcraft:printed_circuit_board", "plastique", 2,
        "Gravé à l'acide, assemblé avec soin. La base des drones.", "Acid-etched, carefully assembled. The base of drones.")
    c.a("transistor", "Transistors et condensateurs", "Transistors and Capacitors", [("pneumaticcraft:transistor", 4), ("pneumaticcraft:capacitor", 4)], "gravure", 1,
        "Les petites pièces qui font les grands circuits.", "The little parts that make big circuits.")
    c.a("assemblage", "La ligne d'assemblage", "The Assembly Line",
        ["pneumaticcraft:assembly_controller", "pneumaticcraft:assembly_platform", "pneumaticcraft:assembly_drill", "pneumaticcraft:assembly_laser"], "circuit", 2,
        "Des bras robotiques percent et gravent au laser, tout seuls.", "Robot arms drill and laser-cut by themselves.")
    c.sec("Le pétrole", "Oil")
    c.a("petrole", "Le pétrole", "Oil", "pneumaticcraft:oil_bucket", "compresseur", 1,
        "Des lacs noirs, cachés sous terre et parfois en surface.|Le pétrole se trouve en lacs ; un seau suffit pour commencer.",
        "Black lakes, hidden underground and sometimes on the surface.|Oil is found in lakes; a bucket is enough to start.")
    c.a("raffinerie", "La raffinerie", "The Refinery", "pneumaticcraft:refinery", "chambre", 2,
        "Le pétrole devient diesel, kérosène, essence.", "Oil becomes diesel, kerosene, gasoline.")
    c.a("usine_thermo", "L'usine thermopneumatique", "The Thermopneumatic Processing Plant", "pneumaticcraft:thermopneumatic_processing_plant", "raffinerie", 1,
        "Chaleur et pression : du lubrifiant, du plastique liquide...", "Heat and pressure: lubricant, liquid plastic...")
    c.a("compresseur_liquide", "Le compresseur à liquide", "The Liquid Compressor", "pneumaticcraft:liquid_compressor", "raffinerie", 1,
        "Le carburant devient de l'air comprimé, bien plus efficacement.", "Fuel becomes compressed air, far more efficiently.")
    c.a("lampe", "La lampe à kérosène", "The Kerosene Lamp", "pneumaticcraft:kerosene_lamp", "raffinerie", 1,
        "Une grande lumière qui chasse les monstres.", "A big light that keeps monsters away.", opt=True)
    c.sec("Armure et drones", "Armour and Drones")
    c.a("drone", "Le drone", "The Drone", ["pneumaticcraft:drone", "pneumaticcraft:programmer"], "circuit", 3,
        "Un petit robot volant que tu programmes toi-même. Il travaille pendant que tu dors.",
        "A little flying robot you program yourself. It works while you sleep.")
    c.a("casque", "Le casque pneumatique", "The Pneumatic Helmet", "pneumaticcraft:pneumatic_helmet", "circuit", 2,
        "Il voit les minerais, les monstres et les objets à travers les murs.", "It sees ores, monsters and items through walls.", opt=True)
    c.a("station_charge", "La station de recharge", "The Charging Station", "pneumaticcraft:charging_station", "compresseur", 1,
        "Elle remplit d'air les outils et l'armure.", "It fills tools and armour with air.")
    c.a("armure", "L'armure pneumatique", "Pneumatic Armour",
        ["pneumaticcraft:pneumatic_chestplate", "pneumaticcraft:pneumatic_leggings", "pneumaticcraft:pneumatic_boots"], "casque", 2,
        "Avec les bonnes améliorations : bottes à réaction, saut, aimant, vision nocturne...",
        "With the right upgrades: jet boots, jumping, magnet, night vision...")
    c.a("bottes", "Les bottes à réaction", "Jet Boots", "pneumaticcraft:jet_boots_upgrade_1", "armure", 2,
        "Tu voles à l'air comprimé.", "You fly on compressed air.")
    c.a("marteau_piqueur", "Le marteau-piqueur", "The Jackhammer", "pneumaticcraft:jackhammer", "station_charge", 1,
        "Pour creuser en ligne, en carré ou en veine.", "To dig in lines, squares or veins.")
    c.a("logistique", "Les drones logistiques", "Logistics Drones",
        ["pneumaticcraft:logistics_drone", "pneumaticcraft:logistics_frame_requester", "pneumaticcraft:logistics_frame_storage"], "drone", 2,
        "Des cadres sur les coffres, et les drones livrent ce qui est demandé.", "Frames on chests, and drones deliver what is requested.")
    c.a("controleur", "Le contrôleur programmable", "The Programmable Controller", "pneumaticcraft:programmable_controller", "drone", 1,
        "Un drone qui ne bouge pas, mais qui travaille autant.", "A drone that doesn't move, but works just as hard.", opt=True)
    c.a("ascenseur", "L'ascenseur pneumatique", "The Pneumatic Elevator", [("pneumaticcraft:elevator_base", 2), ("pneumaticcraft:elevator_frame", 8)], "station_charge", 1,
        "Monter et descendre à l'air comprimé.", "Going up and down on compressed air.", opt=True)
    c.a("minigun", "Le minigun", "The Minigun", ["pneumaticcraft:minigun", "pneumaticcraft:gun_ammo"], "station_charge", 2,
        "Une pluie de balles, à l'air comprimé.", "A hail of bullets, powered by compressed air.", opt=True)
    c.a("tourelle", "La tourelle de garde", "The Sentry Turret", "pneumaticcraft:sentry_turret", "minigun", 1,
        "Elle tire sur les monstres qui entrent dans sa zone.", "It shoots monsters that enter its range.", opt=True)
    c.a("amadron", "La tablette Amadron", "The Amadron Tablet", "pneumaticcraft:amadron_tablet", "logistique", 1,
        "Commande, un drone te livre. Du commerce par la voie des airs.", "Order, and a drone delivers. Trade by air.", opt=True)
    return c


def etoiles(M):
    c = M.chap("etoiles", "soleil_industrie", "Vers les étoiles", "To the Stars", "ad_astra:tier_1_rocket",
               "Ad Astra : fusées, combinaisons spatiales, stations, la Lune et les planètes.",
               "Ad Astra: rockets, space suits, stations, the Moon and the planets.")
    c.sec("Préparer le départ", "Preparing for Launch")
    c.a("acier", "L'acier d'Ad Astra", "Ad Astra Steel", ("ad_astra:steel_ingot", 16), (), 1,
        "Du fer chauffé avec du charbon, dans un four... ou ailleurs.", "Iron heated with coal, in a furnace... or elsewhere.")
    c.a("generateur", "Le générateur à charbon", "The Coal Generator", "ad_astra:coal_generator", "acier", 1,
        "Les machines d'Ad Astra ont besoin d'énergie. On commence simple.", "Ad Astra machines need power. We start simple.")
    c.a("compresseur", "Le compresseur", "The Compressor", "ad_astra:compressor", "acier", 1,
        "Il fabrique les plaques des fusées.", "It makes the rocket plates.")
    c.a("plaques", "Plaques et tiges d'acier", "Steel Plates and Rods", [("immersiveengineering:plate_steel", 8), ("ad_astra:steel_rod", 4)], "compresseur", 1,
        "Le squelette d'une fusée.", "The skeleton of a rocket.")
    c.a("etabli", "L'établi de la NASA", "The NASA Workbench", "ad_astra:nasa_workbench", "compresseur", 2,
        "Toutes les fusées naissent ici.", "Every rocket is born here.")
    c.a("pieces", "Moteur, réservoir et ailerons", "Engine, Tank and Fins",
        ["ad_astra:steel_engine", "ad_astra:steel_tank", ("ad_astra:rocket_fin", 4), "ad_astra:rocket_nose_cone"], "plaques", 1,
        "Chaque pièce de la fusée, une par une.", "Every rocket part, one by one.")
    c.a("petrole", "Le pétrole", "Oil", "ad_astra:oil_bucket", "acier", 1,
        "Le carburant des fusées commence en pétrole.|On trouve du pétrole dans les océans et certains déserts.",
        "Rocket fuel starts as oil.|Oil can be found in oceans and some deserts.")
    c.a("raffinerie", "La raffinerie de carburant", "The Fuel Refinery", "ad_astra:fuel_refinery", "compresseur", 1,
        "Du pétrole, et le voilà prêt à brûler.", "Oil, and it's ready to burn.")
    c.a("carburant", "Le carburant", "Fuel", "ad_astra:fuel_bucket", ["raffinerie", "petrole"], 1,
        "Un plein de fusée, ça fait beaucoup de seaux.", "A rocket's full tank is a lot of buckets.")
    c.a("oxygene", "Le chargeur d'oxygène", "The Oxygen Loader", "ad_astra:oxygen_loader", "compresseur", 1,
        "Dans l'espace, pas d'air. Il faut en emporter.", "In space, no air. You have to bring some.")
    c.a("combinaison", "La combinaison spatiale", "The Space Suit", ["ad_astra:space_helmet", "ad_astra:space_suit", "ad_astra:space_pants",
                                                                     "ad_astra:space_boots"], "oxygene", 2,
        "Remplie d'oxygène, elle te garde en vie.", "Filled with oxygen, it keeps you alive.")
    c.a("pas_de_tir", "Le pas de tir", "The Launch Pad", "ad_astra:launch_pad", "etabli", 1,
        "Une fusée se pose et décolle d'ici.", "A rocket lands and takes off from here.")
    c.a("fusee", "La fusée de palier 1", "The Tier 1 Rocket", "ad_astra:tier_1_rocket", ["etabli", "raffinerie"], 3,
        "Le compte à rebours commence. 3... 2... 1...", "The countdown begins. 3... 2... 1...")
    c.sec("La Lune", "The Moon")
    c.a("lune", "La Lune", "The Moon", M.t_dim("ad_astra:moon", "ad_astra:moon_globe"), ["fusee", "combinaison"], 3,
        "Tu marches là où la lune brille la nuit. La Voie de la Lune prend un autre sens.",
        "You walk where the moon shines at night. The Path of the Moon takes on another meaning.")
    c.a("orbite", "L'orbite terrestre", "Earth Orbit", M.t_dim("ad_astra:earth_orbit", "ad_astra:earth_globe"), "fusee", 1,
        "Tout là-haut, la Terre tourne doucement sous tes pieds.|Une station spatiale se construit en orbite : il faut des matériaux et un peu de courage.",
        "Way up there, the Earth turns gently beneath your feet.|A space station can be built in orbit: it takes materials and a little courage.", opt=True)
    c.a("fromage", "Le fromage de lune", "Moon Cheese", ("ad_astra:cheese", 4), "lune", 1,
        "On l'a toujours dit : la Lune est en fromage.", "We always said it: the Moon is made of cheese.", opt=True)
    c.a("desh", "Le desh", "Desh", ("ad_astra:desh_ingot", 8), "lune", 1,
        "Le métal de la Lune.", "The metal of the Moon.")
    c.a("distributeur", "Le distributeur d'oxygène", "The Oxygen Distributor", "ad_astra:oxygen_distributor", "lune", 2,
        "Une base sur la Lune, où l'on respire sans casque.|Il remplit une pièce fermée d'oxygène.",
        "A base on the Moon where you breathe without a helmet.|It fills a sealed room with oxygen.")
    c.a("gravite", "Le normalisateur de gravité", "The Gravity Normalizer", "ad_astra:gravity_normalizer", "distributeur", 1,
        "La gravité de la Terre, chez toi, sur n'importe quelle planète.", "Earth's gravity, at home, on any planet.", opt=True)
    c.a("rover", "Le rover", "The Rover", "ad_astra:tier_1_rover", "desh", 1,
        "Pour rouler sur les plaines grises.", "To drive across the grey plains.", opt=True)
    c.a("fusee2", "La fusée de palier 2", "The Tier 2 Rocket", "ad_astra:tier_2_rocket", "desh", 2,
        "Plus loin, plus fort.", "Further, stronger.")
    c.sec("Les planètes", "The Planets")
    c.a("mars", "Mars", "Mars", M.t_dim("ad_astra:mars", "ad_astra:mars_globe"), "fusee2", 3,
        "La planète rouge. Poussiéreuse, mais si belle.", "The red planet. Dusty, but so beautiful.")
    c.a("ostrum", "L'ostrum", "Ostrum", ("ad_astra:ostrum_ingot", 8), "mars", 1,
        "Le métal de Mars.", "The metal of Mars.")
    c.a("raptor", "Le raptor martien", "The Martian Raptor", M.kill("ad_astra:martian_raptor"), "mars", 1,
        "Mars n'est pas si déserte.", "Mars is not so deserted.", opt=True)
    c.a("fusee3", "La fusée de palier 3", "The Tier 3 Rocket", "ad_astra:tier_3_rocket", "ostrum", 2,
        "Vers les planètes brûlantes.", "Towards the burning planets.")
    c.a("venus", "Vénus", "Venus", M.t_dim("ad_astra:venus", "ad_astra:venus_globe"), "fusee3", 3,
        "Une planète de feu, sous des pluies acides.", "A planet of fire, under acid rain.")
    c.a("mercure", "Mercure", "Mercury", M.t_dim("ad_astra:mercury", "ad_astra:mercury_globe"), "fusee3", 2,
        "Si près du Soleil que la roche en garde la chaleur.", "So close to the Sun the rock holds its heat.")
    c.a("calorite", "La calorite", "Calorite", ("ad_astra:calorite_ingot", 8), "venus", 1,
        "Le métal de Vénus. Il brûle encore.", "The metal of Venus. It still burns.")
    c.a("netherite_spatiale", "La combinaison en netherite", "The Netherite Space Suit",
        ["ad_astra:netherite_space_helmet", "ad_astra:netherite_space_suit", "ad_astra:netherite_space_pants", "ad_astra:netherite_space_boots"], "venus", 2,
        "Pour survivre à la chaleur de Vénus et de Mercure.", "To survive the heat of Venus and Mercury.")
    c.a("fusee4", "La fusée de palier 4", "The Tier 4 Rocket", "ad_astra:tier_4_rocket", "calorite", 2,
        "La plus grande de toutes.", "The biggest of all.")
    c.a("glacio", "Glacio", "Glacio", M.t_dim("ad_astra:glacio", "ad_astra:glacio_globe"), "fusee4", 4,
        "Une planète gelée, autour d'une autre étoile. Tu es allé plus loin que le Soleil lui-même.",
        "A frozen planet, around another star. You have gone further than the Sun itself.")
    c.a("belier", "Le bélier glacien", "The Glacian Ram", M.kill("ad_astra:glacian_ram"), "glacio", 1,
        "Même sous la glace, la vie s'accroche.", "Even under the ice, life holds on.", opt=True)
    c.a("jet_suit", "La combinaison à réaction", "The Jet Suit",
        ["ad_astra:jet_suit_helmet", "ad_astra:jet_suit", "ad_astra:jet_suit_pants", "ad_astra:jet_suit_boots"], "calorite", 3,
        "Une combinaison spatiale qui vole. Le sommet d'Ad Astra.", "A space suit that flies. The peak of Ad Astra.")
    c.a("globes", "Planter un drapeau", "Plant a Flag", ["ad_astra:white_flag", "ad_astra:red_flag", "ad_astra:blue_flag", "ad_astra:green_flag",
                                                     "ad_astra:yellow_flag", "ad_astra:black_flag"], "glacio", 2,
        "Une planète n'est vraiment visitée qu'avec un drapeau planté dessus.", "A planet isn't really visited until a flag stands on it.", opt=True)
    return c
