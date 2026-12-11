"""Suites ajoutees en 0.9.0 aux chapitres trop courts (rails, airs, ordinateurs, peches, armes a feu), avec plus() :
les quetes existantes ne changent pas, des sections s'ajoutent a la fin. Voir quetes.py pour l'API."""


def _rails(M, c):
    rl = lambda *noms: ["railways:" + n for n in noms]
    c.sec("L'atelier des trains", "The Train Workshop")
    c.a("chaudiere", "La cheminée idéale", "The Perfect Smokestack", "railways:smokestack_coalburner", "cheminee", 1,
        "Une locomotive se reconnaît d'abord à sa fumée. Choisis la sienne.", "You know a locomotive by its smoke first. Choose yours.")
    c.grid("chaudiere", "c", rl("smokestack_coalburner", "smokestack_diesel", "smokestack_long", "smokestack_oilburner", "smokestack_streamlined",
                                "smokestack_woodburner"), cols=6)
    c.a("attelages", "Tous les attelages", "Every Coupling", "railways:knuckle_coupler", "attelage", 1,
        "À vis, à mâchoire, à broche : purement décoratif, terriblement satisfaisant.", "Screw, knuckle, link and pin: purely decorative, terribly satisfying.", opt=True)
    c.grid("attelages", "a", rl("knuckle_coupler", "split_knuckle_coupler", "screwlink_coupler", "link_and_pin", "buffer", "big_buffer"), cols=6)
    c.a("gazole", "Rouler au carburant", "Running on Fuel", ["railways:fuel_tank", "railways:portable_fuel_interface"], "chaudiere", 2,
        "Un réservoir à bord, une interface à quai : le plein se fait tout seul.", "A tank on board, an interface at the platform: refuelling takes care of itself.")
    c.a("wagonnets", "Des wagonnets pas comme les autres", "Unusual Minecarts", ["railways:benchcart", "railways:jukeboxcart"], "draisine", 1,
        "Un établi qui roule, un juke-box qui roule.", "A crafting table on wheels, a jukebox on wheels.", opt=True)
    c.a("casquettes", "L'équipe au complet", "The Whole Crew", "railways:orange_conductor_cap", "conducteur", 2,
        "Une casquette de couleur sur un boîtier d'andésite, et un conducteur embauché de plus.",
        "A coloured cap on an andesite casing, and one more conductor hired.", opt=True)
    c.grid("casquettes", "k", rl(*[f"{x}_conductor_cap" for x in ("white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray", "light_gray",
                                                                  "cyan", "purple", "blue", "brown", "green", "red", "black")]), cols=8)


def _airs(M, c):
    cw = lambda *noms: ["vs_clockwork:" + n for n in noms]
    c.sec("La salle des machines", "The Engine Room")
    c.a("bruleur", "Le brûleur à charbon", "The Coal Burner", "vs_clockwork:coal_burner", "gaz", 2,
        "Chauffe le gaz, gonfle l'enveloppe, quitte le sol.", "Heat the gas, fill the envelope, leave the ground.")
    c.a("conduits", "Conduits et réservoirs", "Ducts and Tanks", [("vs_clockwork:duct", 8), "vs_clockwork:duct_tank", "vs_clockwork:valve_duct"], "bruleur", 1,
        "Le gaz voyage comme l'eau, en plus capricieux.", "Gas travels like water, only moodier.")
    c.a("compresseur", "Le compresseur d'air", "The Air Compressor", ["vs_clockwork:air_compressor", "vs_clockwork:gas_nozzle"], "conduits", 2,
        "Plus de pression, plus de portance.", "More pressure, more lift.")
    c.a("propulseur", "Le propulseur à gaz", "The Gas Thruster", "vs_clockwork:gas_thruster", "compresseur", 3,
        "Quand l'hélice ne suffit plus.", "For when the propeller is no longer enough.")
    c.a("moteur_gaz", "Les moteurs de bord", "On-Board Engines", ["vs_clockwork:gas_engine", "vs_clockwork:sterling_engine"], "conduits", 2,
        "Ils transforment la chaleur en rotation, en plein ciel.", "They turn heat into rotation, high in the sky.")
    c.a("generateur_vapeur", "La vapeur à bord", "Steam Aboard", "vs_clockwork:steam_generator", "moteur_gaz", 2,
        "Un navire autonome ne redescend que s'il le veut.", "A self-sufficient ship only lands if it wants to.")
    c.sec("Le poste de pilotage", "The Flight Deck")
    c.a("capteurs", "Les capteurs", "The Sensors", cw("distance_sensor", "gyroscopic_sensor", "impact_sensor"), "gyroscope", 2,
        "Distance, assiette, choc : le navire sait ce qui lui arrive.", "Distance, attitude, impact: the ship knows what's happening to it.")
    c.a("roue_reaction", "La roue de réaction", "The Reaction Wheel", "vs_clockwork:reactionwheel", "capteurs", 2,
        "Elle tourne dans un sens, le navire tourne dans l'autre.", "It spins one way, the ship turns the other.")
    c.a("gravitron", "Le gravitron", "The Gravitron", "vs_clockwork:gravitron", "wanderlite", 3,
        "Attrape un navire à distance et déplace-le d'un geste.", "Grab a ship from afar and move it with a gesture.")
    c.a("canon_livraison", "Le canon de livraison", "The Delivery Cannon", ["vs_clockwork:delivery_cannon", "vs_clockwork:delivery_chute"], "gravitron", 2,
        "Le courrier arrive vite. Très vite.", "The mail arrives fast. Very fast.", opt=True)
    c.a("barres_bois", "Une barre par bois", "A Helm for Every Wood", "vs_eureka:dark_oak_ship_helm", "envol", 1,
        "Choisis la barre qui va avec ta coque.", "Pick the helm that matches your hull.", opt=True)
    c.grid("barres_bois", "b", [f"vs_eureka:{b}_ship_helm" for b in ("oak", "spruce", "birch", "jungle", "acacia", "dark_oak", "crimson", "warped")], cols=8)
    c.a("radar", "Le radar", "The Radar", "create_radar:radar_bearing", "capteurs", 2,
        "Create Radar : une antenne qui tourne, un écran qui montre ce qui approche.", "Create Radar: a spinning dish and a screen showing what's coming.")
    c.a("ecran_radar", "L'écran du guetteur", "The Lookout's Screen", ["create_radar:monitor", "create_radar:data_link", "create_radar:radar_receiver_block"], "radar", 3,
        "Relie l'antenne à l'écran : plus rien ne te surprendra depuis les nuages.", "Link the dish to the screen: nothing will surprise you from the clouds again.")


def _ordinateurs(M, c):
    ap = lambda *noms: ["advancedperipherals:" + n for n in noms]
    c.sec("Câbler la base", "Wiring the Base")
    c.a("cable", "Le réseau filaire", "The Wired Network", ("computercraft:cable", 16), "modem", 1,
        "Des câbles et des modems filaires : chaque coffre de la base devient lisible.", "Cables and wired modems: every chest in the base becomes readable.")
    c.a("modem_end", "Le modem de l'Ender", "The Ender Modem", "computercraft:wireless_modem_advanced", "cable", 2,
        "Il parle à travers les dimensions.", "It talks across dimensions.")
    c.a("relais", "Le relais de redstone", "The Redstone Relay", ["computercraft:redstone_relay", "advancedperipherals:redstone_integrator"], "cable", 1,
        "Un programme qui ouvre les portes, allume les lampes et coupe les machines.", "A program that opens doors, lights lamps and stops machines.")
    c.a("poche_avancee", "La poche avancée", "Advanced Pocket", "computercraft:pocket_computer_advanced", "poche", 2,
        "En couleur, et avec toi partout.", "In colour, and with you everywhere.")
    c.a("ecran_geant", "Le mur d'écrans", "The Wall of Screens", ("computercraft:monitor_advanced", 12), "avance", 2,
        "Assemble jusqu'à huit moniteurs de large. Affiche ta base en grand.", "Join up to eight monitors across. Show your base in full size.")
    c.sec("Des yeux partout", "Eyes Everywhere")
    c.a("lecteur_blocs", "Le lecteur de blocs", "The Block Reader", ap("block_reader", "energy_detector"), "boitier", 2,
        "L'un lit ce qu'un bloc contient, l'autre ce que tes câbles transportent.", "One reads what a block holds, the other what your cables carry.")
    c.a("memoire", "La mémoire", "Memory", ap("memory_card", "nbt_storage"), "lecteur_blocs", 1,
        "Pour ne rien oublier quand le serveur redémarre.", "So nothing is forgotten when the server restarts.")
    c.a("controle_chunk", "Le contrôleur de zone", "The Chunk Controller", "advancedperipherals:chunk_controller", "tortue_mine", 2,
        "La tortue garde sa zone chargée et travaille même sans toi.", "The turtle keeps its area loaded and works even without you.")
    c.sec("Les âmes mécaniques", "Mechanical Souls")
    c.a("noyau_faible", "Le noyau d'automate", "The Automata Core", "advancedperipherals:weak_automata_core", "tortue_avancee", 2,
        "Une tortue qui a reçu un peu d'âme sait faire ce que les autres ignorent.", "A turtle given a little soul can do what others cannot.")
    c.a("noyau_elevage", "Le noyau fermier", "The Husbandry Core", "advancedperipherals:husbandry_automata_core", "noyau_faible", 3,
        "Elle s'occupe des animaux. Ils ont l'air d'accord.", "It tends the animals. They seem fine with it.")
    c.a("noyau_end", "Le noyau de l'End", "The End Core", "advancedperipherals:end_automata_core", "noyau_faible", 3,
        "Une tortue qui se téléporte. Tu l'auras voulu.", "A turtle that teleports. You asked for it.")


def _peches(M, c):
    ss = lambda *noms: ["sons_of_sins:" + n for n in noms]
    c.sec("Le cabinet de l'anatomiste", "The Anatomist's Cabinet")
    c.a("organes", "Les organes volés", "Stolen Organs", "sons_of_sins:spider_heart", "boucher", 2,
        "Le couperet du boucher prélève ce que l'épée abîme. Chaque monstre a quelque chose à donner.",
        "The butcher's cleaver takes what a sword would ruin. Every monster has something to give.")
    c.grid("organes", "o", ss("heart", "spider_heart", "ice_heart", "blazing_heart", "ribs", "creeper_ribs", "charged_creeper_ribs", "muscle",
                              "enderman_muscle", "ravager_muscle", "strider_muscle", "golem_cuirass"), cols=6)
    c.a("pecheur", "Les outils du pécheur", "The Sinner's Tools", "sons_of_sins:sinful_pickaxe", "acier_ame", 2,
        "Ils chuchotent quand tu creuses.", "They whisper while you dig.")
    c.grid("pecheur", "t", ss(*[f"{m}_{o}" for m in ("flesh", "osseous", "sinful") for o in ("sword", "pickaxe", "axe", "shovel", "hoe")]), cols=5, butin="forge_2")
    c.a("demise", "La chair du trépas", "Flesh of Demise", "sons_of_sins:flesh_of_demise", "organes", 2,
        "N'en mange pas. Vraiment.", "Don't eat it. Really.", opt=True)
    c.a("outil_changeant", "L'outil changeforme", "The Shape-Shifting Tool", "sons_of_sins:shape_shifting_tool", "pecheur", 3,
        "Il devient ce dont tu as besoin, ou ce qu'il a envie d'être.", "It becomes what you need, or whatever it feels like being.")
    c.a("marionnette", "La marionnette de la discorde", "The Puppet of Strife", "sons_of_sins:puppet_of_strife", "sept", 3,
        "Tire un fil, et quelqu'un d'autre souffre.", "Pull a string, and someone else suffers.")
    c.a("disque_peches", "La chanson des péchés", "Song of Sins", "sons_of_sins:sins_music_disc", "sept", 2,
        "À écouter lumière allumée.", "Best heard with the lights on.", opt=True)


PISTOLETS = ("glock_17", "m1911", "m9a4", "cz75", "p320", "hk_mk23", "b93r", "taurus943", "taurus500", "rhino357", "deagle", "timeless50")
MITRAILLETTES = ("uzi", "ump45", "hk_mp5a5", "p90", "vector45")
FUSILS = ("ak47", "type_81", "m16a1", "m16a4", "m4a1", "hk416d", "scar_l", "g36k", "aug", "qbz_95", "qbz_191", "scar_h", "fn_fal", "hk_g3")
PRECISION = ("springfield1873", "kar98", "sks_tactical", "m700", "mk14", "spr15hb", "ai_awp", "m95", "m107")
LOURDES = ("db_short", "db_long", "m870", "m1014", "spas_12", "aa12", "rpk", "fn_evolys", "m249", "minigun", "m320", "rpg7")


def _armes(M, c):
    fusils = lambda ids: [("tacz:modern_kinetic_gun", {"GunId": f"tacz:{i}"}, i) for i in ids]
    c.sec("Le catalogue de l'armurier", "The Gunsmith's Catalogue")
    c.a("pistolets", "Les armes de poing", "Sidearms", "tacz:gun_display_case", "etabli", 1,
        "Légères, rapides à dégainer, parfaites au fond d'une mine.", "Light, quick to draw, perfect at the bottom of a mine.")
    c.grid("pistolets", "g", fusils(PISTOLETS), cols=6, butin="forge_1", choix="choix_forge_1")
    c.a("mitraillettes", "Les pistolets-mitrailleurs", "Submachine Guns", "tacz:ammo_box", "pistolets", 2,
        "Beaucoup de balles, peu de patience.", "Lots of bullets, little patience.")
    c.grid("mitraillettes", "g", fusils(MITRAILLETTES), cols=5, butin="forge_2", choix="choix_forge_1")
    c.a("fusils", "Les fusils d'assaut", "Assault Rifles", "tacz:gun_pegboard", "mitraillettes", 2,
        "Quatorze façons de régler le même problème.", "Fourteen ways to solve the same problem.")
    c.grid("fusils", "g", fusils(FUSILS), cols=7, butin="forge_2", choix="choix_forge_2")
    c.a("precision", "Les fusils de précision", "Precision Rifles", "tacz:target", "fusils", 3,
        "Respire. Vise. Tire une seule fois.", "Breathe. Aim. Fire once.")
    c.grid("precision", "g", fusils(PRECISION), cols=9, butin="forge_3", choix="choix_forge_2")
    c.a("lourdes", "L'artillerie lourde", "Heavy Artillery", "tacz:ammo_storage", "fusils", 3,
        "Fusils à pompe, mitrailleuses et explosifs. Recule d'un pas, puis d'un autre.", "Shotguns, machine guns and explosives. Take a step back, then another.")
    c.grid("lourdes", "g", fusils(LOURDES), cols=6, butin="forge_3", choix="choix_forge_3")
