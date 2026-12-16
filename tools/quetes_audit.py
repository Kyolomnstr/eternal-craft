"""Audit 0.10.0 : objets, boss et creatures que le livre ne demandait pas encore, mod par mod.
Les quetes existantes gardent leurs IDs : tout s'ajoute dans de nouvelles sections, avec plus().
Chaque objet liste ici existe dans le registre du jeu et s'obtient par une recette, un butin ou une creature."""


def G(c, key, fr, en, ns, noms, dfr, den, deps=(), tier=1, cols=None, butin=None, choix=None, opt=False):
    """Une quete centrale (le premier objet) et sa collection (les suivants)."""
    ids = [n if ":" in n else f"{ns}:{n}" for n in noms.split()]
    c.a(key, fr, en, ids[0], deps, tier, dfr, den, opt=opt)
    if len(ids) > 1:
        butin = butin or (c.butin if tier >= 3 or not c.butin else c.butin.replace("_rare", ""))  # rare : quetes cles seulement
        c.grid(key, key, ids[1:], cols=cols, butin=butin, choix=choix)
    return key


# ---------------------------------------------------------------------------------------------- boss
def _boss(M, c):
    c.butin, c.choix = "butin_chasse_rare", "choix_chasse"
    k = M.kill

    def b(key, fr, en, ent, icone, dfr, den, n=1, tier=3, opt=True):
        c.a(key, fr, en, k(ent, n, icone), (), tier, dfr, den, opt=opt)

    c.sec("Les maîtres de Terramity", "The Masters of Terramity")
    b("t_gob", "Gob, roi des gnomes", "Gob, King of Gnomes", "terramity:gob", "terramity:gobs_claymore",
      "Petit peuple, grand roi.|Trouve une Cour des gnomes (forêts sombres et marais), puis clic droit sur la statue de gnome dorée avec un chapeau de gnome rouge (un gnome te donne le sien contre un diamant).",
      "Little folk, big king.|Find a Court of Gnomes (dark forests and swamps), then right-click the golden gnome statue with a red gnome hat (a gnome will trade you its own for a diamond).")
    b("t_super", "Le super renifleur", "The Super Sniffer", "terramity:super_sniffer", "terramity:super_sniffers_pelt",
      "Il cherchait des graines. Il a trouvé la foudre.|Fais tomber la foudre juste à côté d'un renifleur (bâton de foudre de Terramity). Prévois une arène et des abris en obsidienne.",
      "It was looking for seeds. It found lightning.|Strike lightning right next to a sniffer (Terramity's lightning staff). Prepare an arena with obsidian cover.")
    b("t_gardien", "Le gardien des épreuves", "The Trial Guardian", "terramity:trial_guardian", "terramity:perish_staff",
      "Le rempart de la flèche.|Dans une Flèche des épreuves, en plein océan : insère une clé de la flèche dans la serrure. Il ignore tous les projectiles.",
      "Bulwark of the spire.|In a Trial Spire, out in the ocean: put a spire key in the lock. It ignores every projectile.")
    b("t_merlin", "Merlin l'enchanteur", "Enchanter Merlin", "terramity:enchanter_merlin", "terramity:occult_fabric",
      "Le premier des sorciers de l'ombre.|Sur le toit du Nether, dans une Cathédrale chthonienne : pose du tissu occulte sur le piédestal. Circé arrive avec lui.",
      "The first of the Shadow Wizards.|On the Nether roof, in a Chthonic Cathedral: use occult fabric on the pedestal. Circe comes along.")
    b("t_circe", "Circé la sorcière", "Sorceress Circe", "terramity:sorceress_circe", "terramity:conjuror_helmet",
      "Elle laisse les autres se battre à sa place.|Elle apparaît en même temps que Merlin, et invoque des serviteurs.",
      "She lets others do her fighting.|She appears together with Merlin, and summons servants.")
    b("t_gundalf", "L'archimage Gundalf", "Archmage Gundalf", "terramity:gundalf", "terramity:gundalfs_hat_helmet",
      "Le maître des deux autres, et de loin le plus bruyant.|Il entre en scène à la fin du combat contre Merlin et Circé. Reste dans la cathédrale.",
      "Master of the other two, and by far the loudest.|He steps in at the end of the fight against Merlin and Circe. Stay inside the cathedral.")
    b("t_virtue", "La Vertu", "The Virtue", "terramity:virtue", "terramity:archangel_halo",
      "Un ange qui n'a rien de doux.|C'est la lance impie (unholy lance) qui la fait descendre. Regarde sa recette dans JEI.",
      "An angel with nothing gentle about it.|The unholy lance is what brings it down. Check its recipe in JEI.")
    b("t_ultra", "L'ultra renifleur", "The Ultra Sniffer", "terramity:ultra_sniffer", "terramity:ultra_sniffers_pelt",
      "Le plus fort de tous. Ne dis pas qu'on ne t'a pas prévenu.|Refais tomber la foudre sur le super renifleur quand il est en phase 2, avec moins de 10 % de sa vie.",
      "The strongest of them all. Don't say nobody warned you.|Strike the super sniffer with lightning again in phase 2, below 10% health.", tier=4)
    b("t_gatmancer", "Le gatmancien", "The Gatmancer", "terramity:gatmancer", "terramity:requiem",
      "Moitié nécromancien, moitié fine gâchette.|Il surgit du sang stygien.", "Half necromancer, half gunslinger.|He rises from stygian blood.", tier=2)
    b("t_colosses", "Duskrok", "Duskrok", "terramity:duskrok", "terramity:duskrok_greatsword",
      "Une montagne qui marche.", "A mountain that walks.", tier=2)
    b("t_hellrok", "Hellrok", "Hellrok", "terramity:hellrok", "terramity:hellrok_gigaton_hammer",
      "La même montagne, en colère et en feu.", "The same mountain, angry and on fire.", tier=2)
    b("t_uvogre", "L'uvogre", "The Uvogre", "terramity:uvogre", "terramity:accursed_soul",
      "Un ogre bâti avec des troncs d'arbre. On l'entend venir de loin.", "An ogre built like a pile of logs. You can hear it coming from afar.", tier=2)

    c.sec("Magie et vieilles rancunes", "Magic and Old Grudges")
    b("gaia", "La gardienne de Gaïa", "The Guardian of Gaia", "botania:doppleganger", "botania:life_essence",
      "L'esprit de la terre, qui veut savoir si tu la mérites.|Une balise entourée de quatre pylônes de Gaïa, puis un lingot de terracier posé dessus en s'accroupissant.",
      "The spirit of the land, wondering whether you deserve it.|A beacon ringed by four Gaia pylons, then use a terrasteel ingot on it while sneaking.")
    b("chimere", "La chimère sauvage", "The Wilden Chimera", "ars_nouveau:wilden_boss", "ars_nouveau:wilden_tribute",
      "Cornes, ailes et épines, le tout de mauvaise humeur.|Le rituel d'invocation des Wildens, augmenté d'une corne, d'une aile et d'une épine de Wilden.",
      "Horns, wings and spikes, all in a bad mood.|The Wilden summoning ritual, augmented with a Wilden horn, wing and spike.")
    b("prestidigitateur", "Le prestidigitateur", "The Conjurer", "conjurer_illager:conjurer", "conjurer_illager:conjurer_hat",
      "Il sort des lapins de son chapeau. Et des projectiles.|Il habite un petit théâtre, quelque part dans le monde.",
      "He pulls rabbits out of his hat. And projectiles.|He lives in a little theatre, somewhere in the world.", tier=2)

    c.sec("Cauchemars de chair", "Nightmares of Flesh")
    for key, fr, en, ent, icone, dfr, den in (
        ("s_lit", "Le lit qui marche", "The Walking Bed", "walking_bed", "puppet_of_strife",
         "Tu ne dormiras plus jamais tranquille.", "You will never sleep soundly again."),
        ("s_wistiver", "Le Wistiver", "The Wistiver", "wistiver", "wistivers_jaws",
         "Surtout des dents.", "Mostly teeth."),
        ("s_boucher", "Le Boucher", "The Butcher", "butcher", "butcher_cleaver",
         "Il n'a jamais demandé ce que tu voulais commander.", "He never asked what you wanted to order."),
        ("s_kelvin", "Kelvin", "Kelvin", "kelvin", "ether_engine",
         "Froid, précis, et vissé de partout.", "Cold, precise, and bolted all over."),
        ("s_blud", "Blud", "Blud", "blud", "touch_of_greed",
         "Il adore l'or. Il aime moins les voleurs.", "He loves gold. Thieves, not so much."),
        ("s_curse", "La Malédiction", "The Curse", "curse", "cursed_head",
         "On ne l'a pas invitée. Elle est venue quand même.", "Nobody invited it. It came anyway."),
        ("s_prowler", "Le Rôdeur", "The Prowler", "prowler", "hand_of_riot",
         "Ce bruit, derrière toi ? C'est lui.", "That noise behind you? That's him.")):
        b(key, fr, en, "sons_of_sins:" + ent, "sons_of_sins:" + icone, dfr, den, tier=2)

    c.sec("Géants des cavernes", "Giants of the Caves")
    b("luxtru", "Le Luxtructosaurus", "The Luxtructosaurus", "alexscaves:luxtructosaurus", "alexscaves:extinction_spear",
      "La fin des dinosaures, en personne.|Dans les cavernes primordiales : jette le catalyseur sinistre (ominous catalyst) dans le cœur d'un volcan.",
      "The end of the dinosaurs, in person.|In the primordial caves: throw the ominous catalyst into the heart of a volcano.", tier=4)
    b("atlatitan", "L'Atlatitan", "The Atlatitan", "alexscaves:atlatitan", "alexscaves:heavy_bone",
      "Il ne t'a probablement même pas vu.", "It probably didn't even see you.", tier=2)
    b("forsaken", "L'Abandonné", "The Forsaken", "alexscaves:forsaken", "alexscaves:pure_darkness",
      "Les Creux désolés ont un maître, et il entend très bien.", "The Forlorn Hollows have a master, and its hearing is excellent.")
    b("gum_worm", "Le ver de gomme", "The Gum Worm", "alexscaves:gum_worm", "alexscaves:sweet_tooth",
      "Sucré, élastique, et long comme un train.|On peut même le chevaucher, avec deux crochets en sucre d'orge.",
      "Sweet, stretchy, and as long as a train.|You can even ride it, with two candy cane hooks.", tier=2)
    b("magnetron", "Le Magnetron", "The Magnetron", "alexscaves:magnetron", "alexscaves:telecore",
      "Un tas de ferraille qui a pris ses aises.", "A pile of scrap that made itself at home.", tier=2)
    b("berserker", "Le Berserker", "The Berserker", "galosphere:berserker", "galosphere:saltbound_tablet",
      "Il garde les cavernes de sel rose, et il ne compte pas s'arrêter.", "It guards the pink salt caves, and has no plans to stop.", tier=2)

    c.sec("Du ciel au vide", "From the Sky to the Void")
    c.a("oeil_tempete", "L'œil de la tempête", "The Eye of the Storm", "deep_aether:brass_dungeon_key", (), 3,
        "Une tempête avec des yeux, et de la rancune.|Le boss du donjon de laiton, dans Deep Aether. Sa clé ouvre le coffre au trésor.",
        "A storm with eyes, and a grudge.|The brass dungeon's boss, in Deep Aether. Its key opens the treasure chest.", opt=True)
    b("ver_vide", "Le ver du vide", "The Void Worm", "alexsmobs:void_worm", "alexsmobs:void_worm_eye",
      "Il traverse les dimensions comme toi les portes.|Jette un ver mystérieux (mysterious worm) dans le vide de l'End.",
      "It crosses dimensions the way you cross doors.|Throw a mysterious worm into the void of the End.", tier=4)
    b("mosco", "Le Mosco biscornu", "The Warped Mosco", "alexsmobs:warped_mosco", "alexsmobs:hemolymph_sac",
      "Un moustique qui a bu ce qu'il ne fallait pas. Maintenant, il fait trois mètres.",
      "A mosquito that drank the wrong thing. Now it's ten feet tall.")
    b("eetle", "La mère des eetles", "The Brood Eetle", "endergetic:brood_eetle", "endergetic:eetle_egg",
      "Tout le nid l'appelle maman.|Elle dort au fond des grands nids d'eetles, dans l'End.", "The whole nest calls her mum.|She sleeps deep inside the great eetle nests, in the End.")
    b("thrasher", "Le grand Thrasher", "The Great Thrasher", "upgrade_aquatic:great_thrasher", "upgrade_aquatic:thrasher_tooth",
      "Le fond de l'océan avait déjà assez de problèmes.", "The ocean floor already had enough problems.", tier=2)
    b("murene", "La murène des glaces", "The Ice Maze Eel", "aquamirae:eel", "aquamirae:fin",
      "Elle attend sous la banquise, gueule ouverte.", "It waits under the pack ice, jaws open.", tier=2)

    c.sec("Les trophées de chasse", "Hunting Trophies")
    G(c, "tr_terramity", "Le butin des maîtres", "Spoils of the Masters", "terramity",
      "giant_sniffers_hoof gobs_gilded_hat_helmet guardian_grimoire guardians_hand energized_core spiteful_soul lost_soul fortunes_favor "
      "malediction_bracelets swag_glasses gold_medal ultra_sniffer_fur dragon_band archangel_halo angel_feather hellrok_gauntlet",
      "Chaque maître laisse quelque chose derrière lui.", "Every master leaves something behind.", (), 3, 8)
    G(c, "tr_mowzie", "Les restes des légendes", "Remains of Legends", "mowziesmobs",
      "wrought_helmet sculptor_staff geomancer_beads geomancer_robe geomancer_belt geomancer_sandals",
      "Le casque du Wroughtnaut, la tenue du Sculpteur : de quoi faire peur à ton tour.",
      "The Wroughtnaut's helmet, the Sculptor's outfit: your turn to be frightening.", "tr_terramity", 2, 5)
    G(c, "tr_cavernes", "Le butin des profondeurs", "Spoils of the Depths", "alexscaves",
      "tectonic_shard telecore sweet_tooth heavyweight fissile_core immortal_embryo",
      "Encore chauds, encore magnétiques, encore collants.", "Still hot, still magnetic, still sticky.", "tr_terramity", 2, 5)


# ---------------------------------------------------------------------------------------- Terramity
def _terramity(M, c):
    c.butin, c.choix = "butin_lune_rare", "choix_lune"
    t = "terramity"
    c.sec("Les invocations", "The Summonings")
    G(c, "i_gob", "Le chapeau rouge", "The Red Hat", t, "red_gnome_hat_helmet blue_gnome_hat_helmet",
      "Avec ça sur la tête, les gnomes te prendraient presque pour l'un des leurs.|Offre un diamant à un gnome, il te donne son chapeau. C'est la clé du premier boss : clic droit sur la statue dorée de la Cour des gnomes.",
      "With this on your head, the gnomes would almost take you for one of them.|Give a gnome a diamond and it hands you its hat. It's the key to the first boss: right-click the golden statue in the Court of Gnomes.", (), 2)
    G(c, "i_foudre", "Le bâton de foudre", "The Lightning Staff", t, "lightning_staff lightning_sceptre",
      "Le ciel, au bout de ton bras.|Le moyen le plus simple de réveiller le super renifleur. Vise à côté de lui, pas dessus.",
      "The sky at your fingertips.|The easiest way to awaken the super sniffer. Aim next to it, not at it.", "gundalf", 2, opt=True)
    G(c, "i_cle", "La clé de la flèche", "The Spire Key", t, "spire_key giant_dungeon_slab untapped_dimlite",
      "La porte est grande. La serrure aussi.|Elle se trouve dans la Flèche des épreuves, au milieu des océans.",
      "The door is big. So is the lock.|Found inside the Trial Spire, in the middle of the oceans.", "gob", 2)
    c.a("i_sentinelle", "Les sentinelles de la flèche", "Sentries of the Spire",
        [M.kill("terramity:dungeon_sentry", 3), M.kill("terramity:dungeon_effigy", 3)], "i_cle", 2,
        "Elles ne dorment pas. Elles n'ont même pas de paupières.", "They never sleep. They don't even have eyelids.")
    c.a("i_matiere", "La matière noire", "Black Matter", ["terramity:perish_staff", ("terramity:black_matter", 4)], "gardien", 3,
        "Le gardien tombe, la roche cède.|Le bâton du gardien des épreuves fait pourrir le minerai de matière noire de la roche-mère : on peut enfin le miner.",
        "The guardian falls, the rock gives way.|The Trial Guardian's staff decays bedrock black matter ore, so it can finally be mined.")
    G(c, "i_tissu", "Le tissu occulte", "Occult Fabric", t, "occult_fabric chthonic_crystal chthonic_nectar chthonic_cursemark chthonic_shell_casing",
      "Il murmure quand on le plie.|Les créatures du Donjon chthonien (sous les lacs de lave du Nether) en laissent tomber. Il appelle les sorciers de l'ombre.",
      "It whispers when you fold it.|Dropped by the creatures of the Chthonic Dungeon (under the Nether's lava lakes). It calls the Shadow Wizards.", "i_matiere", 3)
    c.a("i_conjureuse", "La tenue de la conjureuse", "The Conjuror's Outfit",
        ["terramity:conjuror_helmet", "terramity:conjuror_chestplate", "terramity:conjuror_leggings", "terramity:conjuror_boots"], "i_tissu", 2,
        "Prise à une conjureuse qui n'en avait plus besoin.", "Taken from a conjurling who no longer needed it.", opt=True)
    c.a("i_merlin", "Les sorciers de l'ombre", "The Shadow Wizards",
        [M.kill("terramity:enchanter_merlin", 1, "terramity:occult_fabric"), M.kill("terramity:sorceress_circe", 1, "terramity:conjuror_helmet")], "i_tissu", 3,
        "Un malaise flotte dans la cathédrale.|Cathédrale chthonienne, sur le toit du Nether. Leur maître Gundalf arrive ensuite.",
        "Unease brews in the cathedral.|Chthonic Cathedral, on the Nether roof. Their master Gundalf comes next.")
    c.a("i_antiprisme", "L'antiprisme", "The Antiprism", "terramity:antiprism", "gundalf", 3,
        "Il avale les couleurs.|Gundalf en laisse : il faut des antiprismes pour les tout derniers métaux.",
        "It swallows colours.|Dropped by Gundalf: the very last metals need antiprisms.")
    c.a("i_vertu", "La Vertu", "The Virtue", M.kill("terramity:virtue", 1, "terramity:archangel_halo"), "hellspec", 3,
        "L'adversaire que même les anges évitent.|Facultatif. Elle répond à l'appel de la lance impie (alliage hellspec et profanum) et laisse des plumes d'ange pour le reverium.",
        "The opponent even angels avoid.|Optional. It answers the call of the unholy lance (hellspec alloy and profanum) and drops angel feathers for reverium.", opt=True)

    c.sec("La mine des merveilles", "The Mine of Wonders")
    G(c, "m_metaux", "Les minerais rares", "Rare Ores", t,
      "iridium_chunk raw_cosmilite daemonium_chunk daemonium raw_profanum profanum conductite gaianite_cluster iridescent_shard prismatic_jewel",
      "Dix matières, dix raisons de redescendre.", "Ten materials, ten reasons to go back down.", (), 2, 5)
    G(c, "m_gabarits", "Les patrons de forge", "Smithing Templates", t,
      "dimlite_upgrade_smithing_template virentium_upgrade_smithing_template cosmilite_upgrade_smithing_template hellspec_upgrade_smithing_template "
      "conductite_upgrade_smithing_template void_upgrade_smithing_template",
      "Sans patron, le plus beau métal reste un lingot.|Cherche-les dans les structures de Terramity et sur ses boss.",
      "Without a template, the finest metal is just an ingot.|Look for them in Terramity's structures and on its bosses.", "m_metaux", 2, 5)
    G(c, "m_ames", "Le marchand d'âmes", "The Soul Merchant", t, "accursed_soul warden_soul spectral_soul",
      "Maudite, gardienne, spectrale : elles ont toutes une histoire.", "Accursed, warden, spectral: each has a story.", "m_metaux", 2)
    G(c, "m_circuits", "La boîte à composants", "The Parts Box", t, "circuit_board electronic_scrap advanced_gun_parts extremely_thick_oil malware cardboard",
      "De l'huile, de la ferraille et un virus. Que peut-il arriver ?", "Oil, scrap and a virus. What could go wrong?", "m_metaux", 1)

    c.sec("La grande armurerie", "The Great Armoury")
    f = dict(butin="forge_3", choix="choix_forge_3")
    G(c, "a_poing", "Les armes de poing", "Handguns", t,
      "handcannon flintlock_pistol flare_gun big_iron advanced_pistol suppressed_advanced_pistol plague_pistol five_thousand_magnum requiem",
      "Du pistolet à silex au gros calibre.", "From flintlock to hand cannon.", (), 2, 4, **f)
    G(c, "a_fusils", "Les fusils", "Rifles", t,
      "advanced_burst_rifle advanced_automatic_rifle elite_rifle anti_material_rifle conductite_laser_rifle antimatter_rifle railgun vulcan",
      "La dernière ne se porte pas. Elle s'assume.", "You don't carry the last one. You commit to it.", "a_poing", 3, 4, **f)
    G(c, "a_pompe", "Les fusils à pompe", "Shotguns", t, "pump_action_shotgun sawed_off_shotgun blunderbuss hellfire_flurry onyx_storm",
      "Viser est facultatif.", "Aiming is optional.", "a_poing", 2, 4, **f)
    G(c, "a_munitions", "Les munitions", "Ammunition", t,
      "gold_round dimlite_round iridium_round antimatter_round daemonium_shotshells hellspec_shotshells virentium_rocket throwing_bomb steel_shell",
      "Une balle pour chaque métal.", "A round for every metal.", "a_poing", 1, 4, **f)
    G(c, "a_caisses", "Les réserves de balles", "Ammo Reserves", t, "ammo_box bottomless_ammo_box proximity_badge",
      "La seconde n'a pas de fond. On a vérifié.", "The second one has no bottom. We checked.", "a_munitions", 2, **f)
    G(c, "a_lames", "Les lames de légende", "Legendary Blades", t,
      "hero_sword crescent_moonblade simmeredge icebrand murasama nyxium_greatsword sword_of_the_imprisoned orders_end stratus_storm_ruler davy_jones "
      "axe_of_unholy_divinity exodium_waraxe",
      "Douze lames. Aucune n'aime rester au fourreau.", "Twelve blades. None of them likes its scabbard.", (), 3, 4, **f)
    G(c, "a_lourds", "Les armes improbables", "Improbable Weapons", t,
      "ball_n_chain hamstick_cudgel plumbers_wrench overclocked_microwave toaster_tart planet_buster meteor_cannon plaguebringer devastation nihility titanomachy "
      "olympus unholy_lance",
      "Oui, c'est bien un micro-ondes.", "Yes, that is a microwave.", "a_lames", 3, 4, **f)
    G(c, "a_sceptres", "Les sceptres et les tomes", "Sceptres and Tomes", t,
      "fireball_sceptre enderswap_sceptre tome_of_commotion tome_of_ascension gaias_tempest cosmic_storm blasphemic_rapture eternal_shadowflame guided_energy_blast kamehameha",
      "La magie qui fait du bruit.", "The noisy kind of magic.", "a_lames", 3, 5, **f)

    c.sec("La bijouterie complète", "The Complete Jewellery")
    b = dict(butin="butin_lune_rare", choix="choix_lune")
    G(c, "b_bagues", "Les bagues simples", "Simple Rings", t,
      "ruby_ring sapphire_ring ring_of_luck ring_of_rejuvenation rush_ring leap_ring life_ring excavation_ring tearstone_ring glass_ring empty_ring express_ring",
      "Dix doigts, douze bagues. Il faudra choisir.", "Ten fingers, twelve rings. You'll have to choose.", (), 2, 4, **b)
    G(c, "b_bagues_plus", "Les bagues serties", "Set Rings", t,
      "ruby_ring_plus sapphire_ring_plus ring_of_luck_plus ring_of_rejuvenation_plus rush_ring_plus leap_ring_plus life_ring_plus band_of_power_plus",
      "La même chose, en mieux.", "The same, but better.", "b_bagues", 3, 4, **b)
    G(c, "b_bagues_rares", "Les anneaux d'exception", "Exceptional Rings", t,
      "prismatic_ring rainbow_ring daemonium_glass_ring gamblers_ring xp_remedy_ring burning_spirit_ring supercharged_speed_ring chaos_heart_ring band_of_drifting",
      "Certains brillent. D'autres brûlent.", "Some shine. Others burn.", "b_bagues_plus", 3, 4, **b)
    G(c, "b_ceintures", "Les ceintures", "Belts", t,
      "leather_belt slam_belt hurricane_belt flameburst_belt blink_belt diamond_studded_belt asteroid_belt kuiper_belt",
      "De la simple boucle de cuir à la ceinture d'astéroïdes.", "From a plain leather buckle to an asteroid belt.", "b_bagues", 2, 4, **b)
    G(c, "b_gants", "Les gantelets", "Gauntlets", t,
      "diamond_gauntlet lava_gauntlet gravity_gauntlet famine_gauntlet gauntlet_of_decay divergency_gauntlet experience_sapping_gauntlet prismatic_gauntlet",
      "Une main de fer, dans un gant de n'importe quoi.", "An iron fist in an anything glove.", "b_ceintures", 2, 4, **b)
    G(c, "b_bracelets", "Les bracelets", "Bracelets", t,
      "power_bracelets poker_chip_bracelets chthonic_curse_bracelets sacred_speed_bracelets electron_bracelets terawatt_bracers exodium_twin_bracelets piston_cuffs",
      "Bonus au tour de bras.", "Bonuses, up to the elbow.", "b_gants", 2, 4, **b)
    G(c, "b_pendentifs", "Les pendentifs protecteurs", "Warding Pendants", t,
      "flameguard_pendant poisonguard_pendant voidguard_pendant blastguard_pendant solar_safeguard_pendant steady_pendant purity_pendant diamond_pendant",
      "À chaque danger son pendentif.", "A pendant for every danger.", "b_bagues", 2, 4, **b)
    G(c, "b_colliers", "Les colliers et amulettes", "Necklaces and Amulets", t,
      "gold_necklace honey_necklace cardboard_necklace holy_heart_necklace nyxs_necklace lava_locket phantom_amulet anxiety_amulet exodium_shield_amulet diamond_earrings",
      "Le collier en carton est, de loin, le plus digne.", "The cardboard necklace is by far the most dignified.", "b_pendentifs", 2, 5, **b)
    G(c, "b_echarpes", "Les écharpes", "Scarves", t,
      "prismatic_scarf focus_scarf rebound_scarf stillness_scarf concealment_scarf seafarer_scarf all_seeing_scarf null_scarf",
      "Il fait froid dans les donjons.", "Dungeons get cold.", "b_ceintures", 2, 4, **b)
    G(c, "b_sarashi", "Les sarashis et les ceintures de toile", "Sarashi and Sashes", t,
      "sarashi swordsmans_sarashi inverse_sarashi prismatic_sarashi shinobi_sash sacrificial_sash shadowflame_sash",
      "La tenue des guerriers qui n'ont pas besoin d'armure.", "The outfit of warriors who need no armour.", "b_echarpes", 2, 4, **b)
    G(c, "b_talismans", "Les talismans", "Talismans", t,
      "headhunter_talisman headhunter_talisman_plus anvil_talisman projectile_defense_talisman stygian_safety_talisman bomb_charm hover_charm_plus hover_charm_plus_plus",
      "Un petit porte-bonheur pour chaque grosse bêtise.", "A small lucky charm for every big mistake.", "b_pendentifs", 2, 4, **b)

    c.sec("Curiosités et remèdes", "Curios and Remedies")
    G(c, "c_des", "Les dés et les pièces", "Dice and Coins", t, "weighted_die die_of_revival nullifying_dice devils_dice fateful_coin",
      "Le premier est pipé. Les autres aussi, mais pas dans ton sens.", "The first one is loaded. So are the others, just not in your favour.", (), 2, 4)
    G(c, "c_lunettes", "Les lunettes et les masques", "Glasses and Masks", t, "eyeglasses eyepatch cyber_glasses void_glasses ancient_stone_mask scuba_gear flippers",
      "Pour voir loin, sous l'eau, ou dans le vide.", "To see far, underwater, or into the void.", "c_des", 1, 4)
    G(c, "c_bocaux", "Les phénomènes en pot", "Phenomena in a Jar", t,
      "hurricane_in_a_jar pot_of_hot_coals magma_stone sharpening_stone shadowflame_stone crystal_heart neutron_star stairway_to_heaven crest_of_the_void "
      "antimatter_pacemaker gaias_grace",
      "Ne secoue pas celui de gauche.", "Don't shake the one on the left.", "c_des", 2, 5)
    G(c, "c_divins", "Les dons du ciel", "Gifts from Above", t,
      "gilded_feather prismatic_feather radiant_honey ambrosia asphodel pearls_of_persephone celestial_brew hubris_of_icarus divine_intervention fragile_divinity "
      "guiding_moonlight holy_chalice forbidden_chalice forbidden_fruit",
      "Les dieux perdent beaucoup d'affaires.", "The gods lose a lot of belongings.", "c_bocaux", 3, 5)
    G(c, "c_pharmacie", "La pharmacie douteuse", "The Dubious Pharmacy", t,
      "the_pill dr_binty adrenaline_tablets melatonin_gummies morphine_pills ibuprofen_capsules acidic_ampoule analeptic_amphora",
      "Lis la notice. Ah non, il n'y en a pas.", "Read the leaflet. Oh wait, there isn't one.", "c_des", 1, 4)
    G(c, "c_gouter", "Le goûter de Terramity", "A Terramity Snack", t,
      "carton_of_milk carton_of_chocolate_milk carton_of_sweetberry_milk carton_of_glowberry_milk bomb_apple echo_candy fermented_apple_cider",
      "Quatre laits, une pomme explosive. Un goûter équilibré.", "Four milks, one exploding apple. A balanced snack.", "c_pharmacie", 1, 4)
    G(c, "c_jouets", "Les jouets", "Toys", t, "cardboard_pop_up_fort spring builder_mitts amp_shield ultrabright_ink_sac warp_whistle shinobis_substitute blood_contract",
      "Un fort en carton, parce que les vrais architectes commencent petit.", "A cardboard fort, because real architects start small.", "c_lunettes", 1, 4)
    G(c, "c_ocarina", "L'ocarina du pouvoir", "The Ocarina of Power", t, "ocarina_of_power "
      + " ".join("music_sheet_of_" + n for n in (
          "power tempo perception everlasting bolstering prosperity good_fortune storms cleansing ghosts resilience the_indomitable defense incombustibility "
          "debilitation rejuvenation daedalus oceanus weakness levitation the_aegis vampirism resourcefulness the_gnome_king the_legendary_super_sniffer "
          "the_trial_guardian the_shadow_wizards the_omnipotent_ultra_sniffer").split()),
      "Chaque partition est un sort. Fausse note interdite.|Les partitions se trouvent dans les coffres et sur les boss. Le guide de Terramity dit où chercher chacune.",
      "Every sheet is a spell. No wrong notes allowed.|Sheets are found in chests and on bosses. Terramity's guidebook tells you where to look for each.", "c_bocaux", 3, 7, "butin_musique", "choix_lune")


# -------------------------------------------------------------------------- nouveaux chapitres communs
def alexsmobs(M):
    c = M.chap("alexsmobs", "equinoxe_aventure", "Les trouvailles d'Alex", "Alex's Finds", "alexsmobs:animal_dictionary",
               "Tout ce que les animaux d'Alex's Mobs laissent derrière eux, et ce qu'on en fait.",
               "Everything the animals of Alex's Mobs leave behind, and what to do with it.", True)
    c.butin, c.choix = "butin_faune", "choix_equinoxe"
    a = "alexsmobs"
    c.sec("Sur la terre ferme", "On Dry Land")
    G(c, "plumes", "Poils, plumes et griffes", "Fur, Feathers and Claws", a,
      "bear_dust roadrunner_feather raccoon_tail bison_fur dropbear_claw kangaroo_hide gazelle_horn rattlesnake_rattle",
      "Le carnet du naturaliste commence par une poche pleine.", "A naturalist's notebook starts with a full pocket.", (), 1, 4)
    G(c, "insectes", "Petites bêtes, petits bouts", "Small Critters, Small Bits", a,
      "maggot cockroach_wing_fragment cockroach_wing cockroach_ootheca centipede_leg tarantula_hawk_wing_fragment tarantula_hawk_wing leafcutter_ant_pupa "
      "mosquito_larva mosquito_proboscis blood_sac",
      "Lave-toi les mains après.", "Wash your hands afterwards.", "plumes", 1, 5)
    G(c, "chapeaux", "La garde-robe du trappeur", "The Trapper's Wardrobe", a,
      "frontier_cap fedora sombrero moose_headgear novelty_hat centipede_leggings emu_leggings rocky_chestplate froststalker_helmet flying_fish_boots "
      "tarantula_hawk_elytra straddle_helmet unsettling_kimono",
      "Tout est utile dans l'élan. Même le chapeau.", "Every part of the moose is useful. Even the hat.", "insectes", 2, 5)
    G(c, "outils", "Les outils étranges", "Strange Tools", a,
      "pocket_sand falconry_hood chorus_on_a_stick vine_lasso shield_of_the_deep tendon_whip skelewag_sword blood_sprayer hemolymph_blaster squid_grapple "
      "endolocator echolocator pupfish_locator enderiophage_rocket shark_tooth_arrow ancient_dart straddleboard straddle_saddle stink_ray",
      "Du sable de poche. Sérieusement.", "Pocket sand. Seriously.", "insectes", 2, 5)
    c.sec("Au fond de l'eau et ailleurs", "Underwater and Elsewhere")
    G(c, "mer", "Les trésors de la plage", "Beach Treasures", a,
      "serrated_shark_tooth lobster_tail fish_bones fish_oil rainbow_jelly rocky_shell spiked_turtle_shell komodo_spit_bottle mimicream",
      "La marée apporte tout. Il suffit d'attendre, ou de plonger.", "The tide brings everything. Just wait, or dive.", (), 1, 4)
    G(c, "enfer", "Les restes du Nether et de l'End", "Nether and End Remains", a,
      "bone_serpent_tooth soul_heart skreecher_soul guster_eye straddlite warped_muscle hemolymph_sac elastic_tendon farseer_arm froststalker_horn "
      "void_worm_mandible dimensional_carver",
      "Le dernier découpe les dimensions. Attention aux doigts.", "The last one cuts through dimensions. Mind your fingers.", "mer", 3, 5)
    c.sec("La table du naturaliste", "The Naturalist's Table")
    G(c, "repas", "Le bivouac", "The Bivouac", a,
      "cooked_lobster_tail banana emu_egg boiled_emu_egg kangaroo_meat cooked_kangaroo_meat kangaroo_burger moose_ribs cooked_moose_ribs cooked_catfish "
      "sopa_de_macaco mosquito_repellent_stew acacia_blossom",
      "Simple, copieux, un peu suspect.", "Simple, filling, slightly suspicious.", (), 1, 5, "butin_cuisine")
    G(c, "delices_alex", "Alex passe en cuisine", "Alex Gets Cooking", "alexsdelight",
      "bison_patty cooked_bison cooked_loose_moose_rib cooked_kangaroo_shank cooked_bunfungus cooked_bunfungus_drumstick cooked_catfish_slice cooked_centipede_leg "
      "gongylidia_bruschetta maggot_salad acacia_blossom_soup lobster_pasta bunfungus_sandwich kangaroo_pasta",
      "La salade d'asticots est meilleure qu'elle en a l'air. À peine.", "The maggot salad is better than it looks. Barely.", "repas", 2, 5, "butin_cuisine")
    G(c, "etendards", "Les étendards du voyageur", "The Traveller's Banners", a,
      "banner_pattern_bear banner_pattern_australia_0 banner_pattern_australia_1 banner_pattern_new_mexico banner_pattern_brazil",
      "Un pays, un animal, un drapeau.", "One land, one animal, one flag.", "repas", 1, 4)
    return c


def reliques(M):
    c = M.chap("reliques", "equinoxe_aventure", "Reliques et curiosités", "Relics and Curiosities", "artifacts:cowboy_hat",
               "Artefacts des coffres, trésors de la banquise, fossiles des grottes et masques de la savane.",
               "Chest artifacts, pack ice treasures, cave fossils and savanna masks.", True)
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    c.sec("Les artefacts", "The Artifacts")
    G(c, "art_tete", "Les couvre-chefs", "Headgear", "artifacts",
      "cowboy_hat plastic_drinking_hat novelty_drinking_hat villager_hat superstitious_hat anglers_hat night_vision_goggles",
      "Deux chapeaux à boissons, parce qu'un seul n'aurait pas suffi.|Les artefacts dorment dans les coffres et les petits feux de camp souterrains. Attention aux coffres qui mordent.",
      "Two drinking hats, because one would never be enough.|Artifacts sleep in chests and small underground campsites. Beware of chests that bite.", (), 2, 4)
    G(c, "art_cou", "Les pendentifs et colliers", "Pendants and Necklaces", "artifacts",
      "cross_necklace panic_necklace shock_pendant flame_pendant thorn_pendant charm_of_sinking scarf_of_invisibility",
      "Un pour brûler, un pour piquer, un pour couler.", "One burns, one stings, one sinks.", "art_tete", 2, 4)
    G(c, "art_mains", "Les gants et les bagues", "Gloves and Rings", "artifacts",
      "power_glove feral_claws fire_gauntlet pocket_piston golden_hook onion_ring pickaxe_heater",
      "La bague en oignon se mange. Elle sert aussi à miner.", "The onion ring is edible. It also helps you mine.", "art_cou", 2, 4)
    G(c, "art_pieds", "Les chaussures", "Footwear", "artifacts",
      "bunny_hoppers aqua_dashers kitty_slippers snowshoes steadfast_spikes flippers rooted_boots",
      "Les chaussons-chats font fuir les creepers. C'est officiel.", "Kitty slippers scare creepers away. It's official.", "art_tete", 2, 4)
    G(c, "art_divers", "Les inclassables", "The Unclassifiable", "artifacts",
      "everlasting_beef eternal_steak universal_attractor antidote_vessel helium_flamingo whoopee_cushion",
      "Un steak éternel. Pour un pack éternel.", "An eternal steak. For an eternal pack.", "art_pieds", 3, 3)

    c.sec("La banquise d'Aquamirae", "Aquamirae's Pack Ice")
    q = "aquamirae"
    G(c, "aq_peche", "Les restes de la banquise", "Remains of the Ice", q,
      "fin esca anglers_fang sharp_bones jellyfish_jelly oxygen_tank pirate_pouch treasure_pouch dead_sea_scroll",
      "Le cimetière de navires rend parfois ce qu'il a pris.", "The ship graveyard sometimes gives back what it took.", (), 1, 4, "butin_peche")
    G(c, "aq_tenue", "La tenue à trois boulons", "The Three-Bolt Suit", q, "three_bolt_suit three_bolt_helmet three_bolt_leggings three_bolt_boots",
      "Le scaphandre des anciens plongeurs. Il grince, mais il tient.", "The old divers' suit. It creaks, but it holds.", "aq_peche", 2, None, "forge_2", "choix_forge_2")
    G(c, "aq_armes", "Les armes des noyés", "Weapons of the Drowned", q,
      "terrible_sword fin_cutter divider whisper_of_the_abyss remnants_saber poisoned_blade poisoned_chakra dagger_of_greed",
      "Elles coupent encore. L'eau froide conserve.", "They still cut. Cold water preserves.", "aq_tenue", 2, 4, "forge_3", "choix_forge_3")
    G(c, "aq_abysse", "L'armure abyssale", "Abyssal Armour", q,
      "abyssal_heaume abyssal_tiara abyssal_leggings abyssal_boots abyssal_amethyst rune_of_the_storm shell_horn",
      "Forgée là où la lumière abandonne.", "Forged where light gives up.", "aq_armes", 3, 4, "forge_3", "choix_forge_3")
    G(c, "aq_table", "Le petit déjeuner de Poséidon", "Poseidon's Breakfast", q, "poseidons_breakfast sea_casserole sea_stew",
      "Même les dieux de la mer ont faim le matin.", "Even sea gods get hungry in the morning.", "aq_peche", 1, None, "butin_cuisine")

    c.sec("Les masques et les légendes", "Masks and Legends")
    m = "mowziesmobs"
    G(c, "mw_masques", "Les masques des Umvuthana", "Umvuthana Masks", m,
      "umvuthana_mask_fear umvuthana_mask_rage umvuthana_mask_bliss umvuthana_mask_misery umvuthana_mask_faith",
      "Peur, rage, joie, peine, foi : cinq visages, cinq pouvoirs.", "Fear, rage, bliss, misery, faith: five faces, five powers.", (), 2, 4, "butin_chasse_rare")
    G(c, "mw_lunes", "Les pattes de lune", "The Moon Paws", m,
      "elokosa_paw_full elokosa_paw_gibbous elokosa_paw_half elokosa_paw_crescent elokosa_paw_new",
      "L'Elokosa change avec la lune. Ses pattes aussi.", "The Elokosa changes with the moon. So do its paws.", "mw_masques", 2, 4, "butin_chasse_rare")
    G(c, "mw_outils", "Les outils des légendes", "Tools of Legend", m, "naga_fang_dagger dart sand_rake bluff_rod foliaath_seed",
      "Une graine de Foliaath, ça se plante. Loin de la maison.", "A Foliaath seed can be planted. Far from home.", "mw_masques", 2, 4, "butin_chasse_rare")
    G(c, "mw_scene", "Le coffre du magicien", "The Magician's Chest", "conjurer_illager", "conjurer_hat throwing_card throwable_ball",
      "Rien dans les mains, tout dans le chapeau.", "Nothing up the sleeve, everything in the hat.", "mw_outils", 2, None, "butin_chasse_rare")
    G(c, "mw_pillards", "Les secrets des pillards", "Illager Secrets", "savage_and_ravage",
      "mask_of_dishonesty conch_of_conjuring blast_proof_plating creeper_spores mischief_arrow",
      "Le masque ment très bien. C'est son métier.", "The mask lies very well. It's its job.", "mw_scene", 2, 4, "butin_chasse_rare")
    G(c, "mw_perles", "Les perles des Endermen", "Enderman Pearls", "endermanoverhaul",
      "corrupted_pearl ancient_pearl bubble_pearl summoner_pearl crimson_pearl warped_pearl enderman_tooth savanna_hood badlands_hood snowy_hood corrupted_shield",
      "Chaque Enderman a sa perle, et chaque perle son caractère.", "Every Enderman has its pearl, and every pearl its temper.", "mw_outils", 2, 5, "butin_chasse_rare")
    G(c, "mw_chasse", "La chasse au boomerang", "Boomerang Hunting", "hunters_return", "boomerang mini_crossbow",
      "Il revient. Toujours. Baisse-toi.", "It comes back. Always. Duck.", "mw_outils", 1)

    c.sec("L'archéologue des grottes", "The Cave Archaeologist")
    s = "sullysmod"
    G(c, "su_fossiles", "Les fossiles", "The Fossils", s,
      "fossilised_bone fossilised_shells fossilised_footstep fossilised_fish fossilised_beak amber_encased_bug petrified_cookie petrified_pillbug",
      "Quelqu'un a perdu un cookie il y a trois millions d'années.", "Somebody lost a cookie three million years ago.", (), 1, 4)
    G(c, "su_tablettes", "Les tablettes anciennes", "Ancient Tablets", s, "ominous_tablet moon_tablet dark_tablet eye_tablet gloomy_tablet mysterious_plate torn_manuscript",
      "Personne ne sait les lire. Tout le monde a une théorie.", "Nobody can read them. Everybody has a theory.", "su_fossiles", 2, 4)
    G(c, "su_perdus", "Les objets perdus", "Lost Property", s,
      "lost_bag lost_shoe lost_journal lost_sketchbook lost_recipe_book lost_bestiary lost_picture_book lost_crown broken_mug broken_bottle rusty_tools copper_spoon "
      "copper_cog snapped_paintbrush soaked_book torn_cloth",
      "Le bureau des objets trouvés est au niveau -40.", "The lost property office is at level -40.", "su_fossiles", 1, 5)
    G(c, "su_bijoux", "Les bijoux du passé", "Jewels of the Past", s,
      "jade_amulet jade_ring emerald_earring golden_belt_buckle primitive_ring primitive_necklace metallic_skull death_whistle stone_mask broken_fancy_dagger "
      "primitive_knife arrowhead ancient_relic",
      "Le sifflet de la mort fonctionne encore. Ne demande pas comment on le sait.", "The death whistle still works. Don't ask how we know.", "su_tablettes", 2, 5)
    G(c, "su_jade", "Le jade", "Jade", s, "jade rough_jade jade_shield jade_upgrade_smithing_template small_geode small_diamond_geode small_emerald_geode tortoise_shell "
      "throwing_knife miners_helmet small_dented_helmet red_cap",
      "Vert, dur, et très demandé.", "Green, hard, and in high demand.", "su_perdus", 2, 5)
    return c


def delices(M):
    c = M.chap("delices", "equinoxe_recueil", "Les délices du monde", "Delights of the World", "twilightdelight:naga_stew",
               "Les cuisines de la Forêt du Crépuscule, de l'océan, des colonies, de la boulangerie et du glacier.",
               "Cuisines of the Twilight Forest, the ocean, the colonies, the bakery and the ice cream parlour.", True)
    c.butin, c.choix = "butin_cuisine", "choix_recueil"
    t = "twilightdelight"
    c.sec("Le restaurant du Crépuscule", "The Twilight Restaurant")
    G(c, "cr_couteaux", "Les couteaux du chef", "The Chef's Knives", t, "ironwood_knife steeleaf_knife knightmetal_knife fiery_knife ice_knife teardrop_sword",
      "Un grand chef commence par un bon couteau. Ou six.", "A great chef starts with a good knife. Or six.", (), 1, 5)
    G(c, "cr_viandes", "Les grillades du Crépuscule", "Twilight Grill", t,
      "cooked_venison_rib cooked_meef_slice cooked_tomahawk_smeak grilled_tomahawk_smeak cooked_insect cooked_naga_meat cooked_yeti_meat grilled_ghast naga_skewers "
      "hydra_skewer ghast_burger hydra_burger meef_wrap yeti_wrap",
      "Le naga se déguste à point. L'hydre, à plusieurs.", "Naga is best medium. Hydra is best shared.", "cr_couteaux", 2, 5)
    G(c, "cr_plats", "Les plats mijotés", "Slow-Cooked Dishes", t,
      "naga_stew glowstew hydra_stew thousand_plant_stew regret_soup yeti_meat_stew naga_meatball_congee witchcraft_bone_broth phantom_bone_broth "
      "glow_venison_rib_with_pasta mushgloom_meef_pasta red_thread_pasta crab_claw_pasta liveroot_pork_fried_rice liveroot_venison_noodle_soup glowing_curry_rice "
      "stuffed_crab_claw fried_hydra_chop fried_insect insect_roll twilight_salad ghast_brain_salad ghast_tentacle_salad thickcut_ghast_fries hydra_stuffed_potato",
      "La soupe du regret porte bien son nom.", "Regret soup is aptly named.", "cr_viandes", 3, 6)
    G(c, "cr_boissons", "Le bar du Crépuscule", "The Twilight Bar", t,
      "thorn_rose_tea torchberry_juice phytochemical_juice glacier_ice_tea twilight_spring tear_drink chaos_ink_drink antler_wine aurora_milkshake "
      "torchberry_milkshake phytochemical_milkshake glacier_milkshake",
      "La larme de ghast se boit fraîche.", "Ghast tears are best served chilled.", "cr_couteaux", 1, 5)
    G(c, "cr_desserts", "Les desserts boréaux", "Northern Desserts", t,
      "aurora_ice_cream torchberry_ice_cream phytochemical_ice_cream glacier_ice_cream twilight_ice_cream rainbow_ice_cream refreshing_ice_cream aurora_cake_slice "
      "torchberry_cake_slice phytochemical_cake_slice glacier_cake_slice twilight_cake_slice aurora_pie_slice torchberry_pie_slice torchberry_cookie naga_chip "
      "chocolate_wafer glacier_popsicle glacier_apple",
      "Une aurore boréale, en cornet.", "The northern lights, in a cone.", "cr_boissons", 2, 5)
    G(c, "cr_113", "L'expérience 113", "Experiment 113", t, "experiment_113 experiment_110 chocolate_113 milky_113 glow_113 honey_113 tomato_sauce_113",
      "Ne demande pas ce qui est arrivé à la 112.", "Don't ask what happened to 112.", "cr_viandes", 1, 4)

    c.sec("La carte de l'océan", "The Ocean Menu")
    G(c, "oc_tentacules", "Tentacules et grands gardiens", "Tentacles and Elder Guardians", "oceansdelight",
      "squid_rings baked_tentacle_on_a_stick cooked_guardian_tail cooked_elder_guardian_slice elder_guardian_roll cabbage_wrapped_elder_guardian fugu_roll "
      "braised_sea_pickle cooked_stuffed_cod honey_fried_kelp seagrass_salad",
      "Le fugu est préparé par un professionnel. Toi, donc.", "The fugu is prepared by a professional. You, that is.", (), 2, 5)
    G(c, "oc_lacs", "Entre lacs et forêts", "Between Lakes and Forests", "abnormals_delight",
      "dune_platter perch_with_mushrooms pike_with_beetroot "
      "mulberry_cookie maple_cookie passion_aloe_nectar pickerelweed_juice",
      "Une perche aux champignons, un biscuit à la mûre, et la vie est plus simple.", "Perch with mushrooms, a mulberry cookie, and life gets simpler.", "oc_tentacules", 2, 5)
    G(c, "oc_gelatine", "La cuisine gluante", "Slimy Cooking", "slime_delight", "slime_pudding slime_rice magma_cream_rice slime_pocky golden_slime_ball bowl_of_goo",
      "Ça tremble. C'est normal.", "It wobbles. That's normal.", "oc_tentacules", 1, 5)

    c.sec("Le glacier et la boulangerie", "Ice Cream and Bakery")
    n = "neapolitan"
    G(c, "gl_glaces", "Les six parfums", "The Six Flavours", n,
      "vanilla_ice_cream chocolate_ice_cream strawberry_ice_cream banana_ice_cream mint_ice_cream adzuki_ice_cream",
      "Vanille, chocolat, fraise, banane, menthe, haricot rouge. Le dernier surprend.", "Vanilla, chocolate, strawberry, banana, mint, red bean. The last one surprises.", (), 1, 5)
    G(c, "gl_milkshakes", "Les milk-shakes", "Milkshakes", n,
      "vanilla_milkshake chocolate_milkshake strawberry_milkshake banana_milkshake mint_milkshake adzuki_milkshake strawberry_banana_smoothie",
      "Avec une paille, s'il te plaît.", "With a straw, please.", "gl_glaces", 1, 4)
    G(c, "gl_douceurs", "Les petites douceurs", "Little Sweets", n,
      "vanilla_fudge vanilla_pudding chocolate_bar strawberry_scones banana_bread mint_candies mint_chocolate chocolate_strawberries vanilla_chocolate_fingers "
      "strawberry_bean_bonbons adzuki_bun adzuki_stew adzuki_curry chocolate_spider_eye bananarrow",
      "L'œil d'araignée au chocolat divise les familles.", "The chocolate spider eye divides families.", "gl_glaces", 2, 5)
    G(c, "gl_boulange", "La vitrine du boulanger", "The Baker's Window", "bakery",
      "croissant rolling_pin bread_knife sandwich vegetable_sandwich grilled_salmon_sandwich grilled_bacon_sandwich bread_with_jam cornet jam_roll strawberry_cupcake "
      "sweetberry_cupcake apple_cupcake strawberry_glazed_cookie sweetberry_glazed_cookie chocolate_glazed_cookie chocolate_truffle misslilitu_biscuit",
      "Ouvert dès l'aube. Le croissant part en premier.", "Open at dawn. The croissants go first.", (), 2, 6)
    G(c, "gl_pizza", "La pizzeria du quartier", "The Local Pizzeria", "refurbished_furniture",
      "cooked_vegetable_pizza cooked_meatlovers_pizza cheese_toastie cheese_sandwich toast sweet_berry_jam_toast glow_berry_jam_toast",
      "Livraison gratuite, si tu habites dans la cuisine.", "Free delivery, if you live in the kitchen.", "gl_boulange", 1, 4)

    c.sec("Les dîners du monde", "Dinners of the World")
    G(c, "di_candle", "Le menu gastronomique", "The Gourmet Menu", "candlelight",
      "fillet_steak tomato_soup mushroom_soup beetroot_salad salad pasta_with_mozzarella pasta_with_bolognese bolognese pasta_with_lettuce chicken_alfredo "
      "chicken_teriyaki chicken_with_vegetables roasted_lamb_with_lettuce roastbeef_with_glazed_carrots beef_with_mushroom_in_wine_and_potatoes beef_tartare "
      "salmon_on_white_wine tropical_fish_supreme khinkali omelet harvest_plate chocolate_mousse",
      "Entrée, plat, dessert, et une bougie pour l'ambiance.", "Starter, main, dessert, and a candle for the mood.", (), 3, 6)
    G(c, "di_service", "La tenue du service", "Dressed for Service", "candlelight",
      "cooking_hat chefs_jacket chefs_pants chefs_boots napkin cloche gold_ring flower_crown dress formal_shirt shirt necktie trousers_and_vest",
      "Le chapeau fait le chef. La cloche fait le suspense.", "The hat makes the chef. The cloche makes the suspense.", "di_candle", 1, 5)
    G(c, "di_ferme", "Les plats de la ferme", "Farmhouse Dishes", "farm_and_charm",
      "goulash farmer_salad simple_tomato_soup barley_soup onion_soup potato_soup pasta_with_onion_sauce corn_grits oatmeal_with_strawberries sausage_with_oat_patty "
      "lamb_with_corn beef_patty_with_vegetables barley_patties_with_potatoes bacon_with_eggs chicken_wrapped_in_bacon roasted_chicken",
      "Après une journée aux champs, tout est bon.", "After a day in the fields, everything tastes good.", "di_candle", 2, 6)
    G(c, "di_colonie", "La cantine de la colonie", "The Colony Canteen", "minecolonies",
      "apple_pie cheddar_cheese feta_cheese tofu yogurt muffin congee pottage rice_ball fried_rice pepper_hummus chicken_broth corn_chowder pea_soup potato_soup squash_soup veggie_soup "
      "eggdrop_soup kebab kimchi pierogi polenta cheese_ravioli meat_ravioli veggie_ravioli pasta_plain pasta_tomato baked_salmon fish_n_chips mutton_dinner "
      "spicy_grilled_chicken veggie_quiche cheese_pizza plain_cheesecake mint_jelly mint_tea yogurt_with_berries",
      "Tes colons ont des goûts de luxe. Nourris-les bien, ils travaillent mieux.", "Your colonists have expensive tastes. Feed them well and they work better.",
      "di_ferme", 3, 8)
    G(c, "di_fromages", "Le plateau de fromages", "The Cheese Board", "meadow",
      "piece_of_cheese piece_of_sheep_cheese piece_of_goat_cheese piece_of_buffalo_cheese piece_of_grain_cheese piece_of_amethyst_cheese piece_of_warped_cheese "
      "cheese_sandwich cheese_roll sausage_with_cheese cooked_buffalo_meat rennet alpine_salt",
      "Le fromage d'améthyste croque un peu.", "The amethyst cheese is a little crunchy.", "di_candle", 2, 5)
    G(c, "di_biere", "La fête de la bière", "The Brewfest", "brewery",
      "dark_brew pretzel sausage breathalyzer brewfest_hat brewfest_hat_red brewfest_regalia brewfest_trousers brewfest_boots brewfest_dress brewfest_blouse brewfest_shoes",
      "L'alcootest est là pour une raison.", "The breathalyser is there for a reason.", "di_service", 2, 5)
    G(c, "di_nature", "Le panier du promeneur", "The Walker's Basket", "upgrade_aquatic",
      "mulberry_pie mulberry_bread mulberry_jam_bottle cooked_pike cooked_perch cooked_lionfish atmospheric:passion_fruit_tart atmospheric:passion_fruit_sorbet "
      "atmospheric:orange_pudding atmospheric:orange_sorbet atmospheric:candied_orange_slices atmospheric:currant_muffin atmospheric:roasted_yucca_fruit "
      "autumnity:pumpkin_bread autumnity:syrup_bottle autumnity:foul_soup autumnity:cooked_turkey_piece ecologics:tropical_stew ecologics:crab_meat ecologics:cooked_prickly_pear "
      "buzzier_bees:honey_bread buzzier_bees:glazed_porkchop hauntedharvest:cornbread hauntedharvest:succotash hauntedharvest:candy_corn hauntedharvest:corn_on_the_cob "
      "supplementaries:pancake supplementaries:candy",
      "Un peu de chaque biome, dans un seul panier.", "A little of every biome in one basket.", "di_ferme", 2, 7)
    return c


# -------------------------------------------------------------------------------------- autres mondes
def _crepuscule(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    t = "twilightforest"
    c.sec("L'arsenal du Crépuscule", "The Twilight Arsenal")
    f = dict(butin="forge_3", choix="choix_forge_3")
    G(c, "x_arcs", "Les quatre arcs", "The Four Bows", t, "triple_bow seeker_bow ice_bow ender_bow",
      "Triple, chercheur, gelé, farceur.", "Triple, seeking, frozen, mischievous.", (), 2, **f)
    G(c, "x_lames", "Les lames du Crépuscule", "Twilight Blades", t,
      "fiery_sword fiery_pickaxe knightmetal_sword knightmetal_axe knightmetal_pickaxe knightmetal_shield ice_sword glass_sword diamond_minotaur_axe giant_sword giant_pickaxe",
      "L'épée de verre ne frappe qu'une fois. Choisis bien.", "The glass sword only strikes once. Choose well.", "x_arcs", 3, 5, **f)
    G(c, "x_sceptres", "Les sceptres de la Liche", "The Lich's Sceptres", t, "twilight_scepter zombie_scepter fortification_scepter",
      "Elle en avait quatre. Le dernier rend la vie, et tu l'as peut-être déjà.", "It had four. The last one restores life, and you may already have it.", "x_arcs", 2)
    G(c, "x_fantome", "L'armure des fantômes", "Phantom Armour", t, "phantom_helmet phantom_chestplate knightmetal_ring armor_shard_cluster",
      "Elle reste avec toi, même après la mort.", "It stays with you, even after death.", "x_lames", 2, **f)
    c.sec("Les trésors de la forêt", "Treasures of the Forest")
    G(c, "x_charmes", "Les charmes", "The Charms", t, "charm_of_life_1 charm_of_life_2 charm_of_keeping_1 charm_of_keeping_2 charm_of_keeping_3",
      "Une seconde chance, ou au moins ton sac.", "A second chance, or at least your bag.", (), 2)
    G(c, "x_outils", "Les outils enchantés", "Enchanted Tools", t,
      "peacock_feather_fan crumble_horn ore_magnet moonworm_queen lamp_of_cinders transformation_powder magic_beans moon_dial tower_key borer_essence",
      "Un éventail, une corne, une reine de vers luisants. Tout est normal.", "A fan, a horn, a glow-worm queen. Perfectly normal.", "x_charmes", 2, 5)
    G(c, "x_cartes", "Les cartes du labyrinthe", "Labyrinth Maps", t, "maze_map_focus maze_map ore_map magic_map_focus raven_feather",
      "Le Minoshroom, lui, n'en a pas besoin.", "The Minoshroom doesn't need one.", "x_outils", 1, 4)
    G(c, "x_gibier", "Le gibier de la forêt", "Forest Game", t, "cooked_venison meef_stroganoff maze_wafer hydra_chop",
      "La côtelette d'hydre repousse l'appétit pour longtemps.", "A hydra chop keeps hunger away for a long time.", "x_charmes", 1, None, "butin_cuisine")
    G(c, "x_etendards", "Les bannières des vaincus", "Banners of the Fallen", t,
      "naga_banner_pattern lich_banner_pattern minoshroom_banner_pattern hydra_banner_pattern knight_phantom_banner_pattern ur_ghast_banner_pattern "
      "alpha_yeti_banner_pattern snow_queen_banner_pattern quest_ram_banner_pattern",
      "Un par boss, à accrocher au-dessus de la cheminée.", "One per boss, to hang above the fireplace.", "x_gibier", 2, 4)


def _aether(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    a = "aether"
    c.sec("Le trésor des donjons", "Dungeon Treasure")
    f = dict(butin="forge_3", choix="choix_forge_3")
    G(c, "x_armes", "Les armes célestes", "Celestial Weapons", a,
      "flaming_sword lightning_sword holy_sword vampire_blade pig_slayer hammer_of_kingbdogz lightning_knife phoenix_bow",
      "Feu, foudre, lumière, et un sucre d'orge.", "Fire, lightning, light, and a candy cane.", (), 3, 4, **f)
    G(c, "x_flechettes", "Les fléchettes", "Darts", a,
      "golden_dart_shooter golden_dart poison_dart_shooter poison_dart enchanted_dart_shooter enchanted_dart",
      "Souffle fort.", "Blow hard.", "x_armes", 1, 5)
    G(c, "x_capes", "Les capes", "Capes", a, "white_cape red_cape blue_cape yellow_cape swet_cape invisibility_cloak valkyrie_cape",
      "L'une d'elles te rend invisible. On ne la retrouve plus.", "One of them makes you invisible. We can't find it anymore.", "x_armes", 2, 4)
    G(c, "x_gants", "Les gants", "Gloves", a,
      "leather_gloves chainmail_gloves golden_gloves diamond_gloves netherite_gloves zanite_gloves gravitite_gloves valkyrie_gloves neptune_gloves phoenix_gloves",
      "Aucune armure n'est complète sans les mains.", "No armour is complete without the hands.", "x_capes", 2, 5, **f)
    G(c, "x_bijoux", "Les bijoux de l'Aether", "Aether Jewellery", a,
      "zanite_ring zanite_pendant iron_ring iron_pendant golden_ring golden_pendant ice_ring ice_pendant",
      "L'anneau de glace gèle l'eau sous tes pas.", "The ice ring freezes the water under your feet.", "x_capes", 2, 4)
    G(c, "x_reliques", "Les reliques du ciel", "Relics of the Sky", a,
      "golden_feather regeneration_stone iron_bubble shield_of_repulsion sentry_boots cloud_staff nature_staff life_shard healing_stone victory_medal golden_parachute",
      "Une bulle en fer. Oui, ça flotte.", "An iron bubble. Yes, it floats.", "x_bijoux", 3, 5)
    G(c, "x_gourmandises", "Les gourmandises du ciel", "Sky Treats", a,
      "blue_gummy_swet golden_gummy_swet white_apple enchanted_berry",
      "Ça rebondit sous la dent, et ça réchauffe en plein ciel.", "It bounces between your teeth, and warms you up in the open sky.", "x_flechettes", 1, 5, "butin_cuisine")
    G(c, "x_moas", "Les œufs de moa", "Moa Eggs", a, "blue_moa_egg white_moa_egg lost_aether_content:brown_moa_egg deep_aether:moa_fodder deep_aether:quail_egg",
      "Chaque couleur saute un peu plus haut que la précédente.", "Each colour jumps a little higher than the last.", "x_gourmandises", 2, 4, "butin_faune")
    c.sec("Plus haut que le ciel", "Higher Than the Sky")
    G(c, "x_tempete", "La forge des tempêtes", "The Storm Forge", "deep_aether",
      "squall_plate stormforged_smithing_template storm_bow stormforged_gloves wind_shield cloud_cape aercloud_necklace blade_of_luck afterburner",
      "Le métal claque comme le tonnerre.|Le donjon de laiton garde presque tout ceci.", "The metal cracks like thunder.|The brass dungeon holds most of this.", (), 3, 4, **f)
    G(c, "x_parures", "Les parures de Deep Aether", "Deep Aether Jewellery", "deep_aether",
      "skyjade_ring skyjade_gloves gravitite_ring stratus_ring stratus_gloves stratus_smithing_template",
      "Le stratus est plus léger que la gravitite. Et bien plus solide.", "Stratus is lighter than gravitite. And much tougher.", "x_tempete", 2, 5, **f)
    G(c, "x_provisions", "Les provisions du voyageur", "The Traveller's Provisions", "deep_aether",
      "cooked_aerglow_fish frozen_goldenleaf_berries golden_swet_ball antidote enchanted_antidote blue_squash_slice green_squash_slice purple_squash_slice",
      "À cette altitude, tout a bon goût.", "At this altitude, everything tastes good.", "x_parures", 1, 4, "butin_cuisine")
    G(c, "x_perdu", "L'Aether perdu", "The Lost Aether", "lost_aether_content",
      "invincibility_gem power_gloves phoenix_cape sentry_shield gravitite_shield shield_of_emile agility_boots swetty_mask flaming_gemstone",
      "Le roi des baleines gardait une belle collection.", "The whale king kept a fine collection.", "x_tempete", 3, 4)


def _alexscaves(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    a = "alexscaves"
    f = dict(butin="forge_3", choix="choix_forge_3")
    c.sec("Objets des six cavernes", "Items of the Six Caves")
    G(c, "x_magnet", "Les aimants", "Magnetism", a,
      "quarry_smasher resistor_shield seeking_arrow holocoder heavyweight notor_gizmo ferrouslime_ball polarity_armor_trim_smithing_template",
      "Attention à ta boussole. Et à tes couverts.", "Mind your compass. And your cutlery.", (), 2, 4, **f)
    G(c, "x_prehisto", "Le vestiaire préhistorique", "The Prehistoric Wardrobe", a,
      "primordial_tunic primordial_helmet primordial_pants primitive_club limestone_spear extinction_spear tough_hide pewen_sap ominous_catalyst",
      "La mode n'a pas tant changé.", "Fashion hasn't changed that much.", "x_magnet", 2, 5, **f)
    G(c, "x_toxique", "La tenue antiradiation", "Radiation Wear", a,
      "hazmat_leggings hazmat_boots polymer_plate uranium_shard charred_remnant toxic_paste radon_bottle remote_detonator",
      "Complète la combinaison avant d'approcher quoi que ce soit de vert.", "Finish the suit before approaching anything green.", "x_prehisto", 2, 4)
    G(c, "x_abysse", "Le coffre des abysses", "The Abyssal Chest", a,
      "sea_staff ortholance magic_conch floater depth_charge ink_bomb glow_ink_bomb gazing_pearl pearl bioluminesscence marine_snow sea_glass_shards",
      "La conque appelle des renforts. Reste poli avec eux.", "The conch calls reinforcements. Be polite to them.", "x_magnet", 3, 5, **f)
    G(c, "x_ombre", "Les outils de l'ombre", "Tools of Shadow", a,
      "desolate_dagger totem_of_possession hood_of_darkness shadow_silk occult_gem vesper_wing corrodent_teeth burrowing_arrow guano moth_dust",
      "Le totem prend le contrôle. De qui, ça dépend.", "The totem takes control. Of whom, it depends.", "x_abysse", 3, 5, **f)
    G(c, "x_bonbon", "La confiserie armée", "Armed Confectionery", a,
      "candy_cane_hook sugar_staff shot_gum frostmint_spear sack_of_sating rainbounce_boots sharpened_candy_cane radiant_essence gumball_pile game_controller",
      "Le gum se recharge avec des boules de gomme. Évidemment.", "The shot gum is loaded with gumballs. Obviously.", "x_toxique", 3, 5, **f)
    G(c, "x_gouter", "Le goûter des cavernes", "Cave Snacks", a,
      "caramel_apple sundae vanilla_ice_cream_scoop chocolate_ice_cream_scoop sweetberry_ice_cream_scoop hot_chocolate_bottle purple_soda_bottle gelatin_red "
      "gelatin_green gelatin_blue gelatin_yellow gelatin_pink sweetish_fish_red gingerbread_crumbs peppermint_powder",
      "Brosse-toi les dents.", "Brush your teeth.", "x_bonbon", 1, 5, "butin_cuisine")
    G(c, "x_cantine", "La cantine du spéléologue", "The Caver's Canteen", a,
      "serene_salad seething_stew primordial_soup cooked_trilocaris_tail cooked_radgill cooked_lanternfish cooked_tripodfish cooked_mussel vesper_stew green_soylent "
      "darkened_apple spelunkie slam",
      "Le soylent vert, c'est... mieux de ne pas savoir.", "Green soylent is... better left unknown.", "x_toxique", 2, 5, "butin_cuisine")


def _undergarden2(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    c.sec("Les restes des profondeurs", "Remains of the Depths")
    G(c, "x_restes", "La besace du fouilleur", "The Digger's Satchel", "undergarden",
      "utheric_shard forgotten_upgrade_smithing_template brute_tusk mogmoss blue_mogmoss blisterbomb goo_ball blood_globule ditchbulb_paste veiled_stew underbean_on_a_stick "
      "twistytwig slop_bowl",
      "Tout colle, tout brille, rien ne sent bon.", "Everything sticks, everything glows, nothing smells good.", (), 2, 5)


def _fin2(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    c.sec("Le laboratoire de l'End", "The End Laboratory")
    G(c, "x_labo", "Les gaz et les éclats", "Gases and Shards", "enlightened_end",
      "gas_jar helium_dart xenon_dart flash_bomb malachite_reflector stardust everglint iridescent_bismuth_gleam glacium stalker_tooth cooked_stalker rooting_blade "
      "ancient_root ennegel_glob adamantite_smithing_template",
      "Respirer l'hélium est drôle. Le xénon, beaucoup moins.", "Breathing helium is funny. Xenon, far less so.", (), 2, 5)


def _nether3(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    c.sec("Le chasseur du Nether", "The Nether Hunter")
    G(c, "x_chasse", "Rien ne se perd", "Nothing Goes to Waste", "nethersdelight",
      "golden_machete diamond_machete netherite_machete hoglin_hide hoglin_loin hoglin_sirloin strider_slice grilled_strider propelpearl warped_moldy_meat nourished_nether:polterpork "
      "nourished_nether:nether_fungus_stew nourished_nether:sludge_ball",
      "Le hoglin entier, de la côte au cuir.", "The whole hoglin, from rib to hide.", (), 2, 5, "butin_cuisine")
    G(c, "x_sel", "Les cavernes de sel et d'argent", "Salt and Silver Caves", "galosphere",
      "saltbound_tablet pink_salt_shard silver_ingot silver_bomb silver_upgrade_smithing_template sterling_horse_armor salted_jerky cured_membrane golden_lichen_cordyceps "
      "glow_flare spectre_flare preserved_flesh",
      "Galosphere cache du sel rose, de l'argent, et de quoi éclairer le tout.", "Galosphere hides pink salt, silver, and something to light it all.", "x_chasse", 2, 5)


def _equipement(M, c):
    c.butin, c.choix = "forge_3", "choix_forge_3"
    c.sec("Les pièces des anciens", "Parts of the Ancients")
    G(c, "x_tetra", "Le coffre du ferrailleur", "The Scrapper's Chest", "tetra",
      "forged_bolt forged_beam forged_mesh quick_latch vent_plate planar_stabilizer thermal_cell combustion_chamber lubricant_dispenser",
      "Les anciens forgeaient mieux que nous. On démonte, on apprend.|Dans les ruines de forge de Tetra.",
      "The ancients forged better than we do. We take apart, we learn.|In Tetra's forge ruins.", (), 2, 4)
    G(c, "x_tetra_outils", "Les outils modulaires", "Modular Tools", "tetra", "modular_double modular_single modular_sword modular_toolbelt",
      "Manche, lame, fixation : change tout, sans jamais rien jeter.", "Handle, blade, binding: change it all, never throw anything away.", "x_tetra", 2)
    G(c, "x_tetra_rares", "Les reliques de la forge", "Relics of the Forge", "tetra", "earthpiercer stonecutter pristine_emerald pristine_diamond pristine_amethyst",
      "Des pierres si pures qu'on hésite à les sertir.", "Stones so pure you hesitate to set them.", "x_tetra_outils", 3, 4)


def _colonies(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    c.sec("Le trésor des envahisseurs", "The Raiders' Treasure")
    G(c, "x_raids", "Pris aux pillards", "Taken from Raiders", "minecolonies",
      "chiefsword iron_scimitar pharaoscepter spear firearrow pirate_hat pirate_top pirate_boots pirate_cap pirate_chest pirate_legs pirate_shoes",
      "Barbares, pirates, momies : ils repartent toujours plus légers.", "Barbarians, pirates, mummies: they always leave lighter.", (), 3, 4, "butin_chasse_rare")
    G(c, "x_gestion", "Le bureau du gouverneur", "The Governor's Desk", "minecolonies", "questlog colonymap resourcescroll banner_rally_guards build_goggles",
      "Des cartes, des listes, et des lunettes pour voir les plans.", "Maps, lists, and goggles to see the blueprints.", "x_raids", 1, 4)


def _elevage(M, c):
    c.butin, c.choix = "butin_faune", "choix_recueil"
    c.sec("Petits compagnons", "Little Companions")
    G(c, "x_critters", "Libellules, loutres et palourdes", "Dragonflies, Otters and Clams", "crittersandcompanions",
      "clam acorn dragonfly_wing silk_lead pearl_necklace_1 pearl_necklace_2 pearl_necklace_3 gold_dragonfly_armor diamond_dragonfly_armor netherite_dragonfly_armor",
      "Une libellule en armure. Pourquoi pas.", "A dragonfly in armour. Why not.", (), 1, 5)
    G(c, "x_enclos", "Les enclos portables", "Portable Pens", "animal_pen", "bird_catcher water_animal_container",
      "Pour déménager sans perdre personne.", "Move house without losing anyone.", "x_critters", 1)


def _qualite2(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    c.sec("La flottille", "The Flotilla")
    G(c, "x_bateaux", "Les bateaux à moteur", "Furnace Boats", "boatload",
      "oak_furnace_boat spruce_furnace_boat birch_furnace_boat jungle_furnace_boat acacia_furnace_boat dark_oak_furnace_boat mangrove_furnace_boat cherry_furnace_boat bamboo_furnace_raft",
      "Un four, une coque, et l'océan devient petit.", "A furnace, a hull, and the ocean gets small.", (), 1, 4)
    G(c, "x_grands", "Les grands bateaux", "Large Boats", "boatload",
      "large_oak_boat large_spruce_boat large_birch_boat large_jungle_boat large_acacia_boat large_dark_oak_boat large_mangrove_boat large_cherry_boat wide_bamboo_raft",
      "De la place pour les amis. Et les coffres.", "Room for friends. And chests.", "x_bateaux", 1, 4)
    G(c, "x_feu", "Naviguer sur la lave", "Sailing on Lava", "boatload",
      "crimson_boat crimson_chest_boat crimson_furnace_boat large_crimson_boat warped_boat warped_chest_boat warped_furnace_boat large_warped_boat",
      "Le bois du Nether ne brûle pas. Toi, si.", "Nether wood doesn't burn. You do.", "x_grands", 2, 4)
    G(c, "x_poches", "Le fond des poches", "The Bottom of Your Pockets", "supplementaries",
      "key slingshot bomb bomb_spiky bubble_blower confetti_popper flute lunch_basket altimeter slice_map soap wrench quiver rope_arrow dispenser_minecart bunting hat_stand",
      "Une clé, un lance-pierre, du savon : l'équipement du héros.", "A key, a slingshot, some soap: a hero's kit.", "x_bateaux", 1, 6)
    G(c, "x_quark", "Les petits plus de Quark", "Quark's Little Extras", "quark",
      "trowel abacus pickarang flamerang seed_pouch torch_arrow pathfinders_quill forgotten_hat diamond_heart soul_bead",
      "Le pickarang mine et revient. Le meilleur employé du monde.", "The pickarang mines and comes back. Employee of the month, forever.", "x_poches", 2, 5)


def _discotheque(M, c):
    c.butin, c.choix = "butin_musique", "choix_recueil"
    c.sec("L'orchestre", "The Orchestra")
    G(c, "x_orchestre", "Les instruments", "The Instruments", "xercamusic",
      "lyre banjo drum cymbal xylophone tubular_bell sansula violin cello flute saxophone oboe redstone_guitar french_horn bass_guitar trumpet redstone_piano organ",
      "Dix-huit instruments, et zéro voisin pour se plaindre.", "Eighteen instruments, and zero neighbours to complain.", (), 2, 6)
    G(c, "x_crepuscule", "La bande-son du Crépuscule", "The Twilight Soundtrack", "twilightforest",
      "music_disc_radiance music_disc_steps music_disc_superstitious music_disc_home music_disc_wayfarer music_disc_findings music_disc_maker music_disc_thread music_disc_motion",
      "Neuf disques, une forêt entière.", "Nine discs, one whole forest.", "x_orchestre", 2, 4)
    G(c, "x_rares", "Les disques oubliés", "Forgotten Discs", "sullysmod",
      "music_disc_scour music_disc_sunken_past mowziesmobs:music_disc_petiole neapolitan:music_disc_hullabaloo vs_clockwork:music_disc_wanderlust "
      "upgrade_aquatic:music_disc_atlantis botania:record_gaia_1 botania:record_gaia_2",
      "Ceux que la collection n'avait pas encore.", "The ones your collection was still missing.", "x_orchestre", 2, 4)


# --------------------------------------------------------------------------------------- Voie de la Lune
def _botania2(M, c):
    c.choix = "choix_lune"
    b = "botania"
    c.sec("Les baguettes et les outils", "Rods and Tools")
    G(c, "x_baguettes", "Les baguettes", "The Rods", b,
      "dirt_rod skydirt_rod terraform_rod cobble_rod water_rod tornado_rod fire_rod divining_rod smelt_rod exchange_rod rainbow_rod gravity_rod missile_rod",
      "Treize baguettes. Aucune ne tourne les œufs.", "Thirteen rods. None of them beats eggs.", (), 3, 5)
    G(c, "x_lentilles", "Les lentilles de mana", "Mana Lenses", b,
      "lens_normal lens_speed lens_power lens_time lens_efficiency lens_bounce lens_gravity lens_mine lens_damage lens_phantom lens_magnet lens_explosive lens_influence "
      "lens_weight lens_paint lens_fire lens_piston lens_light lens_warp lens_redirect lens_firework lens_flare lens_messenger lens_tripwire",
      "Un diffuseur, vingt-quatre caractères.", "One spreader, twenty-four tempers.", "x_baguettes", 3, 6)
    G(c, "x_armes", "Les armes de la nature", "Nature's Weapons", b,
      "terra_axe star_sword thunder_sword ender_dagger livingwood_bow crystal_bow thorn_chakram flare_chakram mana_gun slingshot glass_pickaxe elementium_shears manasteel_shears",
      "La hache de terre abat l'arbre entier. Salue-le avant.", "The terra axe fells the whole tree. Say goodbye first.", "x_baguettes", 3, 5, "forge_3", "choix_forge_3")
    c.sec("Le coffret à babioles", "The Bauble Box")
    G(c, "x_anneaux", "Les anneaux", "The Rings", b,
      "mana_ring mana_ring_greater aura_ring aura_ring_greater magnet_ring magnet_ring_greater water_ring swap_ring dodge_ring mining_ring pixie_ring reach_ring",
      "L'aimant d'abord. Toujours l'aimant d'abord.", "Magnet first. Always magnet first.", (), 2, 4)
    G(c, "x_pendentifs", "Pendentifs, ceintures et capes", "Pendants, Belts and Cloaks", b,
      "ice_pendant lava_pendant super_lava_pendant cloud_pendant super_cloud_pendant blood_pendant travel_belt super_travel_belt speed_up_belt knockback_belt holy_cloak "
      "unholy_cloak balance_cloak invisibility_cloak third_eye monocle tiny_planet goddess_charm diva_charm itemfinder bauble_box",
      "La petite planète tourne autour de toi. Flatteur.", "The tiny planet revolves around you. Flattering.", "x_anneaux", 3, 6)
    G(c, "x_pratique", "Les objets pratiques", "Handy Items", b,
      "mana_mirror crafting_halo auto_crafting_halo flower_bag black_hole_talisman temperance_stone spell_cloth ender_hand spawner_mover cacophonium slime_bottle sextant "
      "astrolabe phantom_ink obedience_stick vine_ball incense_stick vial flask mana_cookie mana_bottle",
      "Le sextant ne sert pas à naviguer. Le reste non plus.", "The sextant isn't for sailing. Neither is the rest.", "x_anneaux", 2, 6)
    G(c, "x_etincelles", "Le réseau de mana", "The Mana Network", b,
      "spark_upgrade_dispersive spark_upgrade_dominant spark_upgrade_recessive spark_upgrade_isolated corporea_spark corporea_spark_master laputa_shard world_seed "
      "black_lotus blacker_lotus overgrowth_seed",
      "La corporea range tes coffres pendant que tu cueilles des fleurs.", "Corporea sorts your chests while you pick flowers.", "x_pratique", 3, 5)
    G(c, "x_volontes", "Les volontés anciennes", "The Ancient Wills", b,
      "life_essence ancient_will_ahrim ancient_will_dharok ancient_will_guthan ancient_will_torag ancient_will_verac ancient_will_karil dice",
      "Gaïa les garde. Elle ne les donne pas, elle les perd.", "Gaia keeps them. She doesn't give them, she loses them.", "x_pendentifs", 3, 4)
    G(c, "x_graines", "Les graines de pâture", "Pasture Seeds", b,
      "grass_seeds podzol_seeds mycelium_seeds dry_seeds golden_seeds vivid_seeds scorched_seeds infused_seeds mutated_seeds horn_grass horn_leaves horn_snow",
      "Repeins la prairie, une graine à la fois.", "Repaint the meadow, one seed at a time.", "x_pratique", 1, 4)
    G(c, "x_cosmetiques", "La garde-robe du botaniste", "The Botanist's Wardrobe", b,
      " ".join("cosmetic_" + n for n in (
          "botanist_emblem black_bowtie black_tie red_glasses puffy_scarf engineer_goggles eyepatch wicked_eyepatch red_ribbons pink_flower_bud polka_dotted_bows "
          "blue_butterfly cat_ears witch_pin devil_tail kamui_eye googly_eyes four_leaf_clover clock_eye unicorn_horn devil_horns hyper_plus ancient_mask eerie_mask "
          "alien_antenna anaglyph_glasses orange_shades groucho_glasses thick_eyebrows lusitanic_shield tiny_potato_mask questgiver_mark thinking_hand").split()),
      "Trente-trois accessoires parfaitement inutiles. Donc indispensables.", "Thirty-three perfectly useless accessories. Essential, then.", "x_graines", 2, 8)


def _malum2(M, c):
    c.choix = "choix_lune"
    m = "malum"
    c.sec("Runes et talismans", "Runes and Trinkets")
    G(c, "x_runes", "Les runes portées", "Worn Runes", m,
      " ".join("rune_of_" + n for n in (
          "idle_restoration culling reinforcement volatile_distortion dexterity aliment_cleansing reactive_shielding fervor motion loyalty warding haste the_aether "
          "the_seas the_arena the_hells bolstering sacrificial_empowerment spell_mastery the_heretic unnatural_stamina twinned_duration toughness igneous_solace").split()),
      "Vingt-quatre pierres, vingt-quatre promesses.", "Twenty-four stones, twenty-four promises.", (), 3, 6)
    G(c, "x_bijoux", "La bijouterie des esprits", "Spirit Jewellery", m,
      "ornate_ring ornate_necklace gilded_belt runic_brooch elaborate_brooch glass_brooch gluttonous_brooch ring_of_curative_talent ring_of_arcane_prowess "
      "ring_of_manaweaving ring_of_alchemical_mastery ring_of_desperate_voracity ring_of_the_hoarder ring_of_the_demolitionist necklace_of_the_mystic_mirror "
      "necklace_of_tidal_affinity necklace_of_the_narrow_edge necklace_of_blissful_harmony belt_of_the_starved belt_of_the_prospector belt_of_the_magebane",
      "Un peu d'âme dans chaque maille.", "A little soul in every link.", "x_runes", 3, 7)
    c.sec("Au bord du vide", "On the Edge of the Void")
    G(c, "x_vide", "Les présents du puits", "Gifts of the Well", m,
      "void_salts null_slate mnemonic_fragment auric_embers malignant_pewter_plating anomalous_design complete_design fused_consciousness",
      "Le puits pleureur rend toujours quelque chose. Jamais ce que tu as jeté.", "The weeping well always gives something back. Never what you threw in.", (), 3, 4)
    G(c, "x_vide_bijoux", "Les parures du vide", "Void Trinkets", m,
      "ring_of_the_endless_well ring_of_echoing_arcana ring_of_growing_flesh ring_of_gruesome_concentration necklace_of_the_hidden_blade necklace_of_the_watcher "
      "belt_of_the_limitless",
      "Elles te regardent. Surtout la dernière que tu as posée.", "They are watching you. Especially the last one you put down.", "x_vide", 3, 4)
    G(c, "x_vide_armes", "Les armes du jugement", "Weapons of Judgement", m,
      "weight_of_worlds edge_of_deliverance tyrving mnemonic_hex_staff staff_of_the_auric_flame erosion_scepter soul_stained_steel_knife catalyst_lobber",
      "Le poids des mondes, à deux mains.", "The weight of worlds, two-handed.", "x_vide", 3, 4, "forge_4", "choix_forge_4")
    G(c, "x_artifice", "Les pièces du creuset", "Crucible Parts", m,
      "mending_diffuser impurity_stabilizer shielding_apparatus warping_engine accelerating_inlay prismatic_focus_lens blazing_diode intricate_assembly stellar_mechanism "
      "spectral_lens spectral_optic",
      "Un creuset bien réglé travaille deux fois mieux.", "A well-tuned crucible works twice as well.", (), 2, 5)
    G(c, "x_matieres", "Le garde-manger macabre", "The Macabre Pantry", m,
      "rotting_essence grim_talc astral_weave living_flesh alchemical_calx cthonic_gold cluster_of_brilliance chunk_of_brilliance blazing_quartz_fragment poppet "
      "concentrated_gluttony splash_of_gluttony lamplighters_tongs esoteric_spool tophat",
      "De la chair vivante, au frais, à côté du beurre.", "Living flesh, kept cool, next to the butter.", "x_artifice", 2, 5)


def _embers2(M, c):
    c.choix = "choix_lune"
    e = "embers"
    c.sec("L'atelier des braises", "The Ember Workshop")
    G(c, "x_porter", "Porter la braise", "Carrying Ember", e,
      "ember_jar ember_cartridge ember_ring ember_belt ember_amulet ember_bulb dawnstone_mail ashen_amulet nonbeliever_amulet explosion_charm",
      "Une braise autour du cou tient chaud tout l'hiver.", "An ember around your neck keeps you warm all winter.", (), 2, 5)
    G(c, "x_modif", "Les améliorations d'armes", "Weapon Upgrades", e,
      "superheater cinder_jet blasting_core caster_orb resonating_bell flame_barrier eldritch_insignia intelligent_apparatus diffraction_barrel focal_lens shifting_scales "
      "winding_gears",
      "L'enclume de l'aube accepte tout. Ta patience, moins.", "The dawnstone anvil takes anything. Your patience, less so.", "x_porter", 3, 6, "forge_3", "choix_forge_3")
    G(c, "x_armes", "Les outils de cendre", "Tools of Ash", e,
      "clockwork_axe grandhammer tyrfing inflictor_gem tinker_lens smoky_tinker_lens codebreaking_slate ashen_goggles ashen_leggings ashen_boots ashen_fabric",
      "Tyrfing frappe plus fort ceux qui se croient protégés.", "Tyrfing hits harder those who think they're protected.", "x_modif", 3, 5, "forge_3", "choix_forge_3")
    G(c, "x_matieres", "Les aspects des métaux", "Aspects of Metals", e,
      "iron_aspectus copper_aspectus lead_aspectus silver_aspectus dawnstone_aspectus ember_crystal_cluster wildfire_core isolated_materia archaic_circuit glimmer_crystal "
      "glimmer_lamp adhesive",
      "L'alchimie est une affaire de mesure. Et de brûlures.", "Alchemy is a matter of measure. And burns.", "x_porter", 2, 5)


def _forbidden(M, c):
    c.butin, c.choix = "butin_lune_rare", "choix_lune"
    fa = "forbidden_arcanus"
    c.sec("Le grimoire interdit", "The Forbidden Grimoire")
    G(c, "x_marteaux", "Les marteaux de forgeron", "Blacksmith Gavels", fa,
      "wooden_blacksmith_gavel stone_blacksmith_gavel golden_blacksmith_gavel iron_blacksmith_gavel diamond_blacksmith_gavel blacksmith_gavel_head",
      "Un seul coup, deux fois plus de minerai.", "One strike, twice the ore.", (), 2, 5, "forge_2", "choix_forge_2")
    G(c, "x_dragon", "Les arcanes du dragon", "Draconic Arcana", fa,
      "draco_arcanus_staff draco_arcanus_scepter draco_arcanus_arrow boom_arrow mystical_dagger slimec_pickaxe dragon_scale silver_dragon_scale golden_dragon_scale aquatic_dragon_scale",
      "Le souffle du dragon, sans le dragon.", "Dragon breath, minus the dragon.", "x_marteaux", 3, 5, "forge_3", "choix_forge_3")
    G(c, "x_reliques", "Les reliques corrompues", "Corrupted Relics", fa,
      "eternal_stella artisan_relic elementarium crimson_stone maledictus_pact dark_matter dark_rune corrupted_arcane_crystal corrupti_dust xpetrified_orb",
      "L'Eternal Stella rend un outil incassable. Pour l'éternité, donc.", "The Eternal Stella makes a tool unbreakable. For eternity, then.", "x_dragon", 3, 5)
    G(c, "x_cabinet", "Le cabinet de l'occultiste", "The Occultist's Cabinet", fa,
      "lens_of_veritatis sanity_meter spectral_eye_amulet purifying_soap test_tube golden_feather bat_wing bat_soup tentacle cooked_tentacle zombie_arm shiny_zombie_arm "
      "splash_aureal_bottle arcane_bone_meal edelwood_stick spawner_scrap wax obsidian_ingot",
      "Le savon est là pour ta conscience.", "The soap is there for your conscience.", "x_marteaux", 2, 6)


def _hexerei3(M, c):
    c.choix = "choix_lune"
    h = "hexerei"
    c.sec("Le placard de la sorcière", "The Witch's Closet")
    G(c, "x_balais", "Le garage à balais", "The Broom Garage", h,
      "willow_broom witch_hazel_broom broom_seat broom_waterproof_tip broom_keychain broom_whistle moon_dust_brush herb_enhanced_broom_brush gold_rings",
      "Siffle, il arrive.", "Whistle, and it comes.", (), 2, 4)
    G(c, "x_sacoches", "Les sacoches", "The Satchels", h, "small_satchel medium_satchel large_satchel replacer_satchel ender_satchel",
      "Elles s'accrochent au balai. Les courses aussi.", "They hang from the broom. So does the shopping.", "x_balais", 2, 4)
    G(c, "x_tenue", "La tenue de la sorcière", "Witchwear", h, "mushroom_witch_hat reading_glasses crow_ankh_amulet crow_blank_amulet warhammer",
      "Un chapeau champignon et des lunettes : le conseil t'attend.", "A mushroom hat and glasses: the coven awaits.", "x_balais", 2, 4)
    G(c, "x_flacons", "Les flacons et les cires", "Vials and Waxes", h,
      "blood_bottle tallow_bottle animal_fat wax_blend waxing_kit cloth infused_fabric selenite_shard moon_dust mandrake_flowers mugwort_flowers yellow_dock_flowers mindful_trance_blend",
      "Étiquette-les. Vraiment.", "Label them. Really.", "x_sacoches", 1, 5)


def _ars3(M, c):
    c.choix = "choix_lune"
    a = "ars_nouveau"
    c.sec("Rituels et tenues", "Rituals and Robes")
    G(c, "x_rituels", "Les tablettes de rituel", "Ritual Tablets", a,
      " ".join("ritual_" + n for n in (
          "burrowing challenge binding awakening disintegration sunrise conjure_island_plains conjure_island_desert cloudshaping restoration animal_summon forestation "
          "warping containment scrying gravity flowering sanctuary fertility overgrowth harvest wilden_summon").split())
      + " ars_elemental:ritual_tesla_coil ars_elemental:ritual_squirrels ars_elemental:ritual_attraction ars_elemental:ritual_repulsion ars_elemental:ritual_detection",
      "Un brasero, une tablette, et le monde t'obéit un peu.", "A brazier, a tablet, and the world obeys you a little.", (), 3, 7)
    G(c, "x_fils", "Les fils enchantés", "Enchanted Threads", a,
      "blank_thread " + " ".join("thread_" + n for n in (
          "depths heights whirlisprig drygmy high_step spellpower life_drain starbuncle chilling undying feather warding gliding immolation amethyst_golem magic_capacity "
          "kindling wixie repairing").split()) + " ars_elemental:thread_spore ars_elemental:thread_shock ars_elemental:thread_summon",
      "De la haute couture, au sens propre.", "Haute couture, quite literally.", "x_rituels", 2, 6)
    G(c, "x_robes", "Les trois métiers de la magie", "The Three Trades of Magic", a,
      "arcanist_robes arcanist_hood arcanist_leggings arcanist_boots battlemage_robes battlemage_hood battlemage_leggings battlemage_boots sorcerer_leggings sorcerer_boots",
      "Sorcier, arcaniste, mage de guerre : choisis ta garde-robe.", "Sorcerer, arcanist, battlemage: pick your wardrobe.", "x_fils", 3, 5, "forge_3", "choix_forge_3")
    G(c, "x_elements", "Les robes des éléments", "Robes of the Elements", "ars_elemental",
      "fire_robes fire_hat fire_leggings fire_boots aqua_robes aqua_hat aqua_leggings aqua_boots air_robes air_hat air_leggings air_boots earth_robes earth_hat earth_leggings earth_boots",
      "Feu, eau, air, terre. Le tri se fait en machine à part.", "Fire, water, air, earth. Wash separately.", "x_robes", 3, 4, "forge_3", "choix_forge_3")
    G(c, "x_outils", "Le nécessaire du mage", "The Mage's Essentials", a,
      "wand spell_bow spell_crossbow enchanters_shield enchanters_eye warp_scroll stable_warp_scroll void_jar jar_of_light dominion_wand dowsing_rod potion_flask "
      "splash_flask_cannon lingering_flask_cannon alchemists_crown jump_ring ring_of_potential ring_of_greater_discount belt_of_unstable_gifts amulet_of_mana_regen "
      "summon_focus shapers_focus runic_chalk",
      "Le parchemin de téléportation stable ne se trompe presque jamais.", "The stable warp scroll is almost never wrong.", (), 2, 6)
    G(c, "x_essences", "Les essences", "The Essences", a,
      "abjuration_essence conjuration_essence manipulation_essence air_essence earth_essence fire_essence water_essence ars_elemental:anima_essence experience_gem greater_experience_gem",
      "Sept écoles de magie, en poudre.", "Seven schools of magic, powdered.", "x_outils", 2, 5)
    G(c, "x_prismes", "Les lentilles de sort", "Spell Lenses", "ars_elemental",
      "homing_prism_lens arc_prism_lens rainbow_prism_lens acceleration_prism_lens deceleration_prism_lens piercing_prism_lens spell_horn caster_bag siren_charm firenando_charm",
      "Plie la lumière, et le sort suit.", "Bend the light, and the spell follows.", "x_essences", 2, 5)


def _enchant3(M, c):
    c.butin, c.choix = "butin_lune_rare", "choix_lune"
    c.sec("Les flèches et les sceaux", "Arrows and Sigils")
    G(c, "x_fleches", "Les flèches spéciales", "Special Arrows", "apotheosis", "broadhead_arrow obsidian_arrow explosive_arrow iron_mining_arrow diamond_mining_arrow",
      "Certaines minent. D'autres explosent. Lis l'étiquette.", "Some mine. Others explode. Read the label.", (), 1, 4)
    G(c, "x_sceaux", "Les sceaux", "The Sigils", "apotheosis",
      "gem_fused_slate sigil_of_withdrawal sigil_of_rebirth sigil_of_enhancement sigil_of_unnaming uncommon_material inert_trident infused_breath warden_tendril",
      "Reprendre une gemme, renommer une épée, recommencer.", "Recover a gem, rename a sword, start over.", "x_fleches", 3, 4)


# --------------------------------------------------------------------------------------- Voie du Soleil
def _mekanism(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    m = "mekanism"
    c.sec("Le garde-robe du futur", "The Wardrobe of the Future")
    G(c, "x_modules", "Les modules de la MekaSuit", "MekaSuit Modules", m,
      " ".join("module_" + n + "_unit" for n in (
          "energy laser_dissipation radiation_shielding electrolytic_breathing inhalation_purification vision_enhancement nutritional_injection dosimeter geiger jetpack "
          "charge_distribution gravitational_modulating elytra gyroscopic_stabilization hydrostatic_repulsor locomotive_boosting motorized_servo hydraulic_propulsion "
          "magnetic_attraction frost_walker color_modulation").split())
      + " mekanismgenerators:module_solar_recharging_unit mekanismgenerators:module_geothermal_generator_unit",
      "Vole, respire, nage et mange sans lever le petit doigt.", "Fly, breathe, swim and eat without lifting a finger.", (), 3, 6)
    G(c, "x_modules_outil", "Les modules du Meka-Outil", "Meka-Tool Modules", m,
      " ".join("module_" + n + "_unit" for n in (
          "excavation_escalation attack_amplification farming shearing silk_touch fortune blasting vein_mining teleportation").split()),
      "Un outil pour tout. Un module pour chaque chose.", "One tool for everything. One module for each thing.", "x_modules", 3, 5)
    G(c, "x_equip", "L'équipement de terrain", "Field Gear", m,
      "electric_bow flamethrower jetpack_armored free_runners_armored hdpe_elytra canteen energy_tablet seismic_reader geiger_counter dosimeter network_reader gauge_dropper "
      "dictionary configuration_card crafting_formula portable_qio_dashboard",
      "Le compteur Geiger fait tic. S'il fait trac, cours.", "The Geiger counter goes tick. If it goes tock, run.", "x_modules", 2, 6)
    G(c, "x_paxels", "Les paxels", "The Paxels", "mekanismtools",
      "wood_paxel stone_paxel iron_paxel gold_paxel diamond_paxel netherite_paxel bronze_paxel steel_paxel refined_glowstone_paxel refined_obsidian_paxel",
      "Pioche, hache et pelle, en un seul manche.", "Pickaxe, axe and shovel on a single handle.", "x_equip", 2, 4, "forge_2", "choix_forge_2")
    G(c, "x_boucliers", "Les boucliers", "The Shields", "mekanismtools",
      "bronze_shield osmium_shield steel_shield refined_glowstone_shield refined_obsidian_shield",
      "Cinq façons de dire non.", "Five ways to say no.", "x_paxels", 2, 5, "forge_2", "choix_forge_2")
    c.sec("Les réserves de l'ingénieur", "The Engineer's Reserves")
    G(c, "x_paliers", "Les installateurs de palier", "Tier Installers", m,
      "advanced_tier_installer elite_tier_installer ultimate_tier_installer upgrade_filter upgrade_muffling upgrade_gas upgrade_anchor upgrade_stone_generator",
      "Améliore une machine sans même la démonter.", "Upgrade a machine without even taking it down.", (), 2, 4)
    G(c, "x_qio", "Les disques QIO", "QIO Drives", m, "qio_drive_hyper_dense qio_drive_time_dilating qio_drive_supermassive",
      "Le dernier plie l'espace. Range-le bien.", "The last one bends space. Store it safely.", "x_paliers", 3)
    G(c, "x_enrichis", "Les matières enrichies", "Enriched Materials", m,
      "enriched_carbon enriched_redstone enriched_diamond enriched_refined_obsidian enriched_gold enriched_tin enriched_iron alloy_atomic electrolytic_core teleportation_core "
      "hdpe_rod hdpe_stick bio_fuel substrate",
      "La même poignée de poudre, dix fois plus de travail.", "The same handful of dust, ten times the work.", "x_paliers", 2, 5)
    G(c, "x_nucleaire", "Le rayon radioactif", "The Radioactive Shelf", m,
      "pellet_plutonium pellet_polonium reprocessed_fissile_fragment yellow_cake_uranium fluorite_gem mekanismgenerators:hohlraum mekanismgenerators:solar_panel",
      "Ne mange pas le gâteau jaune.", "Do not eat the yellow cake.", "x_enrichis", 3, 4)
    G(c, "x_ballons", "Les ballons", "The Balloons", "mekanismadditions",
      "red_balloon orange_balloon yellow_balloon lime_balloon green_balloon cyan_balloon aqua_balloon light_blue_balloon blue_balloon purple_balloon magenta_balloon "
      "pink_balloon dark_red_balloon brown_balloon white_balloon light_gray_balloon gray_balloon black_balloon",
      "Après la fusion nucléaire, un peu de légèreté.", "After nuclear fusion, something lighter.", "x_paliers", 1, 6)


def _immersive(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    i = "immersiveengineering"
    c.sec("L'atelier complet", "The Complete Workshop")
    G(c, "x_munitions", "Les balles du revolver", "Revolver Rounds", i,
      "casull armor_piercing buckshot silver he dragons_breath homing wolfpack potion flare firework speedloader empty_casing empty_shell",
      "Une balle-feu d'artifice, pour fêter chaque tir réussi.", "A firework round, to celebrate every hit.", (), 2, 5, "forge_2", "choix_forge_2")
    G(c, "x_ameliorations", "Les pièces d'amélioration", "Tool Upgrades", i,
      " ".join("toolupgrade_" + n for n in (
          "drill_waterproof drill_lube drill_damage drill_fortune drill_capacity revolver_bayonet revolver_magazine revolver_electro chemthrower_focus "
          "chemthrower_multitank railgun_scope railgun_capacitors shield_flash shield_shock shield_magnet buzzsaw_spareblades powerpack_antenna powerpack_induction "
          "powerpack_tesla powerpack_magnet").split()),
      "Une baïonnette sur un revolver. L'ingénieur a toujours raison.", "A bayonet on a revolver. The engineer is always right.", "x_munitions", 3, 5)
    G(c, "x_equip", "Le matériel de l'ingénieur", "The Engineer's Kit", i,
      "toolbox screwdriver wirecutter voltmeter survey_tools maintenance_kit jerrycan earmuffs glider powerpack shield chemthrower fluorescent_tube drillhead_iron sawblade "
      "rockcutter grindingdisk",
      "Le casque antibruit est obligatoire. On ne t'entend pas discuter.", "Ear protection is mandatory. We can't hear you arguing.", "x_munitions", 2, 6)
    G(c, "x_moules", "Les moules de la presse", "Press Moulds", i,
      "mold_gear mold_rod mold_bullet_casing mold_wire mold_packing_4 mold_packing_9 mold_unpacking blueprint",
      "Une presse sans moule, c'est juste un gros bruit.", "A press without a mould is just a loud noise.", (), 2, 4)
    G(c, "x_pieces", "Les composants", "Components", i,
      "component_iron component_steel component_electronic component_electronic_adv circuit_board electron_tube light_bulb plate_duroplast ersatz_leather hemp_fabric "
      "waterwheel_segment windmill_blade windmill_sail wooden_grip gunpart_barrel gunpart_drum gunpart_hammer ingot_hop_graphite",
      "L'étagère du fond, enfin complète.", "The back shelf, finally complete.", "x_moules", 2, 6)
    G(c, "x_wagonnets", "Les wagonnets utiles", "Useful Minecarts", i,
      "minecart_woodencrate minecart_reinforcedcrate minecart_woodenbarrel minecart_metalbarrel wirecoil_structure_rope wirecoil_structure_steel wirecoil_redstone "
      "wirecoil_copper_ins wirecoil_electrum_ins",
      "La mine roule, les câbles suivent.", "The mine rolls, the wires follow.", "x_pieces", 1, 4)


def _pneumatic(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    p = "pneumaticcraft"
    c.sec("Les drones et les armes", "Drones and Weapons")
    G(c, "x_drones", "L'escadrille", "The Squadron", p, "harvesting_drone guard_drone collector_drone programming_puzzle network_api network_data_storage network_io_port "
      "network_registry network_node diagnostic_subroutine",
      "Un drone qui récolte, un qui garde, un qui ramasse. Et toi, tu regardes.", "One harvests, one guards, one collects. And you watch.", (), 2, 5)
    G(c, "x_armes", "Le canon à air", "The Air Cannon", p,
      "vortex_cannon micromissiles gun_ammo_incendiary gun_ammo_weighted gun_ammo_ap gun_ammo_explosive gun_ammo_freezing",
      "Le vortex pousse tout le monde. Même les amis.", "The vortex pushes everyone. Even friends.", "x_drones", 2, 4, "forge_3", "choix_forge_3")
    G(c, "x_forets", "Les forets du marteau-piqueur", "Jackhammer Bits", p, "drill_bit_iron drill_bit_compressed_iron drill_bit_diamond drill_bit_netherite",
      "Les voisins du dessous te saluent.", "The downstairs neighbours say hello.", "x_armes", 2)
    c.sec("Modules et améliorations", "Modules and Upgrades")
    G(c, "x_modules", "Les modules de tube", "Tube Modules", p,
      "safety_tube_module pressure_gauge_module flow_detector_module air_grate_module regulator_tube_module charging_module logistics_module redstone_module vacuum_module "
      "thermostat_module module_expansion_card",
      "Le premier évite l'explosion. Commence par le premier.", "The first one prevents explosions. Start with the first one.", (), 2, 5)
    G(c, "x_cartes", "Les cartes d'amélioration", "Upgrade Cards", p,
      " ".join(n + "_upgrade" for n in (
          "volume dispenser item_life entity_tracker block_tracker speed search coordinate_tracker range security magnet charging armor night_vision scuba inventory "
          "flippers standby minigun radiation_shielding gilded ender_visor stomp elytra chunkloader").split())
      + " jumping_upgrade_1 jumping_upgrade_2 jumping_upgrade_3 jumping_upgrade_4 jet_boots_upgrade_2 jet_boots_upgrade_3 jet_boots_upgrade_4 jet_boots_upgrade_5",
      "Trente-trois cartes. Le vrai jeu commence ici.", "Thirty-three cards. The real game starts here.", "x_modules", 3, 7)
    G(c, "x_outils", "La trousse du technicien", "The Technician's Pouch", p,
      "air_canister reinforced_air_canister gps_tool gps_area_tool remote seismic_sensor memory_stick classify_filter logistics_configurator camo_applicator transfer_gadget "
      "heat_frame spawner_agitator crop_support reinforced_chest_kit smart_chest_kit bandage",
      "Un bandage, au cas où la pression monterait.", "A bandage, in case the pressure rises.", "x_modules", 2, 6)
    G(c, "x_pieces", "Les pièces détachées", "Spare Parts", p,
      "pneumatic_cylinder turbine_blade turbine_rotor cannon_barrel solar_wafer solar_cell logistics_core upgrade_matrix spawner_core compressed_iron_gear pcb_blueprint "
      "assembly_program_laser assembly_program_drill assembly_program_drill_laser",
      "Garde toujours une pièce d'avance.", "Always stay one part ahead.", "x_outils", 2, 5)
    G(c, "x_cantine", "La friture sous pression", "Pressure Frying", p, "salmon_tempura chips cod_n_chips sourdough sourdough_bread",
      "Même l'ingénieur a faim.", "Even engineers get hungry.", "x_outils", 1, 4, "butin_cuisine", "choix_recueil")


def _ae2(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    a = "ae2"
    c.sec("La réserve du réseau", "The Network's Stockroom")
    G(c, "x_cellules", "Les cellules, de 1k à 256k", "Cells, 1k to 256k", a,
      "item_storage_cell_4k item_storage_cell_16k fluid_storage_cell_4k fluid_storage_cell_16k fluid_storage_cell_64k fluid_storage_cell_256k cell_component_1k cell_component_4k "
      "cell_component_16k cell_component_64k cell_component_256k item_cell_housing fluid_cell_housing view_cell",
      "Tout ranger, c'est une vocation.", "Storing everything is a calling.", (), 2, 5)
    G(c, "x_portables", "Les cellules portables", "Portable Cells", a,
      "portable_item_cell_1k portable_item_cell_4k portable_item_cell_16k portable_item_cell_64k portable_item_cell_256k portable_fluid_cell_1k portable_fluid_cell_4k "
      "portable_fluid_cell_16k portable_fluid_cell_64k portable_fluid_cell_256k",
      "Un entrepôt dans la poche.", "A warehouse in your pocket.", "x_cellules", 2, 5)
    G(c, "x_cartes_ae", "Les cartes", "The Cards", a,
      "basic_card advanced_card redstone_card void_card fuzzy_card inverter_card crafting_card equal_distribution_card energy_card memory_card megacells:greater_energy_card "
      "megacells:compression_card ae2wtlib:magnet_card ae2wtlib:quantum_bridge_card",
      "La carte du vide efface le trop-plein. Sans regret.", "The void card deletes the overflow. No regrets.", "x_cellules", 2, 5)
    G(c, "x_outils_ae", "Les outils de quartz", "Quartz Tools", a,
      "certus_quartz_wrench certus_quartz_cutting_knife nether_quartz_wrench nether_quartz_cutting_knife network_tool charged_staff entropy_manipulator color_applicator "
      "meteorite_compass wireless_crafting_terminal ae2wtlib:wireless_pattern_access_terminal ae2wtlib:wireless_pattern_encoding_terminal wireless_receiver wireless_booster",
      "Le manipulateur d'entropie chauffe, refroidit, et inquiète.", "The entropy manipulator heats, cools, and worries.", "x_cartes_ae", 2, 5)
    G(c, "x_spatial", "L'espace en boîte", "Boxed Space", a,
      "spatial_storage_cell_16 spatial_storage_cell_128 spatial_cell_component_2 spatial_cell_component_16 spatial_cell_component_128",
      "Cent vingt-huit blocs de côté, dans une disquette.", "One hundred twenty-eight blocks a side, on a floppy.", "x_portables", 3, 4)
    G(c, "x_mega_cellules", "Les cellules MEGA", "MEGA Cells", "megacells",
      "item_storage_cell_4m item_storage_cell_16m item_storage_cell_64m item_storage_cell_256m fluid_storage_cell_1m fluid_storage_cell_4m fluid_storage_cell_16m "
      "fluid_storage_cell_64m fluid_storage_cell_256m cell_component_1m cell_component_4m cell_component_16m cell_component_64m cell_component_256m bulk_item_cell "
      "accumulation_processor_press decompression_module",
      "Il n'y aura jamais assez de pierre taillée pour les remplir. Essaie quand même.", "There will never be enough cobblestone to fill them. Try anyway.", "x_spatial", 3, 6)
    G(c, "x_pieces_ae", "Les pièces de réseau", "Network Parts", a,
      "formation_core annihilation_core quartz_fiber toggle_bus cable_anchor storage_monitor conversion_monitor energy_level_emitter cable_pattern_provider cable_interface "
      "charged_certus_quartz_crystal fluix_pearl sky_dust logic_processor_press calculation_processor_press engineering_processor_press silicon_press",
      "Le petit matériel qui fait les grands réseaux.", "Small parts make great networks.", "x_cartes_ae", 2, 6)
    G(c, "x_etendu", "Le réseau étendu", "The Extended Network", "expatternprovider",
      "ex_pattern_access_part ex_interface_part ex_export_bus_part ex_import_bus_part infinity_cell pattern_modifier tag_storage_bus tag_export_bus mod_storage_bus mod_export_bus "
      "precise_export_bus precise_storage_bus threshold_export_bus threshold_level_emitter active_formation_plane me_packing_tape wireless_tool ex_crafting_terminal",
      "Filtrer par mot-clé : le rêve de tout archiviste.", "Filter by tag: every archivist's dream.", "x_pieces_ae", 3, 6)


def _reseaux(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    d = "integrateddynamics"
    c.sec("Toutes les pièces logiques", "All the Logic Parts")
    G(c, "x_lecteurs", "Les lecteurs", "The Readers", d,
      "part_block_reader part_fluid_reader part_machine_reader part_audio_reader part_network_reader part_extradimensional_reader labeller wrench facade",
      "Le monde parle. Les lecteurs écoutent.", "The world talks. Readers listen.", (), 2, 4)
    G(c, "x_ecrivains", "Les rédacteurs", "The Writers", d,
      "part_inventory_writer part_machine_writer part_entity_writer part_effect_writer part_audio_writer part_static_light_panel part_dynamic_light_panel portable_logic_programmer "
      "variable_transformer_input variable_transformer_output logic_director",
      "Maintenant, réponds-lui.", "Now answer back.", "x_lecteurs", 2, 5)
    G(c, "x_tunnels", "Les tunnels du monde", "World Tunnels", "integratedtunnels",
      "part_importer_energy part_exporter_energy part_interface_energy part_importer_fluid part_exporter_fluid part_importer_world_item part_exporter_world_item part_importer_world_fluid "
      "part_exporter_world_fluid part_importer_world_energy part_exporter_world_energy",
      "Ils posent, cassent et pompent sans machine.", "They place, break and pump without any machine.", "x_ecrivains", 3, 5)


def _energie(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    p = "powah"
    c.sec("Piles et condensateurs", "Batteries and Capacitors")
    G(c, "x_batteries", "Les batteries", "The Batteries", p,
      "battery_starter battery_basic battery_hardened battery_blazing battery_niotic battery_spirited battery_nitro",
      "Sept piles, sept façons de ne jamais tomber en panne.", "Seven batteries, seven ways to never run out.", (), 2, 4)
    G(c, "x_condensateurs", "Les condensateurs", "The Capacitors", p,
      "capacitor_basic_tiny capacitor_basic capacitor_basic_large capacitor_hardened capacitor_blazing capacitor_niotic capacitor_spirited capacitor_nitro dielectric_rod dielectric_casing "
      "photoelectric_pane thermoelectric_plate",
      "Charge, décharge, recommence.", "Charge, discharge, repeat.", "x_batteries", 2, 5)
    G(c, "x_perles", "Les outils de Powah", "Powah Tools", p, "wrench aerial_pearl blank_card binding_card charged_snowball",
      "La boule de neige chargée. Hiver électrique.", "The charged snowball. Electric winter.", "x_batteries", 1, 4)
    G(c, "x_bigreactors", "Les lingots exotiques", "Exotic Ingots", "bigreactors", "magentite_ingot ridiculite_ingot inanite_ingot insanite_ingot anglesite_crystal benitoite_crystal energycore",
      "Leurs noms deviennent de plus en plus déraisonnables. Leur puissance aussi.", "Their names get sillier and sillier. So does their power.", "x_condensateurs", 3, 4)


def _etoiles(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    a = "ad_astra"
    c.sec("Le hangar", "The Hangar")
    G(c, "x_moteurs", "Les moteurs de fusée", "Rocket Engines", a,
      "desh_engine ostrum_engine calorite_engine desh_tank ostrum_tank calorite_tank engine_frame fan",
      "Trois métaux, trois grondements.", "Three metals, three roars.", (), 2, 4)
    G(c, "x_materiel", "Le matériel du cosmonaute", "The Cosmonaut's Kit", a,
      "zip_gun ti_69 gas_tank large_gas_tank wrench etrionic_capacitor oxygen_gear wheel photovoltaic_etrium_cell ice_shard",
      "La calculatrice spatiale sait tout, sauf le chemin du retour.", "The space calculator knows everything, except the way home.", "x_moteurs", 2, 5)
    G(c, "x_minerais", "Les minerais d'ailleurs", "Ores from Elsewhere", a, "raw_desh raw_ostrum raw_calorite desh_plate ostrum_plate calorite_plate",
      "Trois planètes au fond du sac.", "Three planets at the bottom of your bag.", "x_moteurs", 1, 5)


def _create(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    k = "create"
    c.sec("Le placard de l'horloger", "The Clockmaker's Cupboard")
    G(c, "x_pieces", "Les petites pièces", "Small Parts", k,
      "propeller whisk brass_hand rose_quartz sturdy_sheet brass_sheet golden_sheet powdered_obsidian sand_paper red_sand_paper transmitter crafter_slot_cover minecart_coupling "
      "package_filter tree_fertilizer",
      "Un bon horloger a toujours un fouet dans la poche.", "A good clockmaker always has a whisk in their pocket.", (), 1, 5)
    G(c, "x_outils", "Les outils de bureau", "Desk Tools", k,
      "linked_controller crafting_blueprint empty_schematic cardboard cardboard_sword netherite_diving_helmet netherite_diving_boots copper_diving_boots",
      "L'épée en carton n'a jamais blessé que des ego.", "The cardboard sword has only ever wounded egos.", "x_pieces", 2, 4)
    G(c, "x_gouter", "Le goûter de l'atelier", "The Workshop Snack", k,
      "builders_tea bar_of_chocolate sweet_roll chocolate_glazed_berries honeyed_apple",
      "Le thé du bâtisseur fait construire plus vite. Prouvé.", "Builder's tea makes you build faster. Proven.", "x_pieces", 1, 4, "butin_cuisine", "choix_recueil")
    G(c, "x_addition", "Les fils et les bobines", "Wires and Spools", "createaddition",
      "capacitor copper_wire iron_wire gold_wire electrum_wire spool gold_spool electrum_spool festive_spool electrum_ingot electrum_sheet electrum_rod electrum_amulet copper_rod iron_rod "
      "gold_rod brass_rod diamond_grit_sandpaper biomass biomass_pellet",
      "La bobine festive clignote. Toute l'année.", "The festive spool twinkles. All year round.", "x_outils", 2, 7)


def _create_extras(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    b = "createbigcannons"
    c.sec("L'école d'artillerie", "Artillery School")
    G(c, "x_fusees", "Les fusées d'obus", "Shell Fuzes", b,
      "timed_fuze proximity_fuze delayed_impact_fuze wired_fuze inertia_fuze delayed_inertia_fuze create_radar:guided_fuze",
      "À l'heure, à l'impact, ou juste un peu après.", "On time, on impact, or just a little after.", (), 2, 4)
    G(c, "x_poudres", "Les poudres", "Propellants", b,
      "packed_gunpowder guncotton packed_guncotton congealed_nitro hardened_nitro nitropowder",
      "Plus ça durcit, plus il faut marcher doucement.", "The harder it gets, the softer you should walk.", "x_fusees", 2, 5)
    G(c, "x_culasses", "Culasses et ressorts", "Breeches and Springs", b,
      "cast_iron_sliding_breechblock bronze_sliding_breechblock steel_sliding_breechblock steel_screw_lock nethersteel_screw_lock recoil_spring quickfiring_mechanism "
      "cast_iron_autocannon_breech_extractor bronze_autocannon_breech_extractor steel_autocannon_breech_extractor",
      "Un canon sans recul ? Un canon sans ressort.", "A cannon with no recoil? A cannon with no spring.", "x_fusees", 2, 5)
    G(c, "x_obus", "Les munitions d'autocanon", "Autocannon Rounds", b,
      "ap_autocannon_round flak_autocannon_round machine_gun_round tracer_tip ram_rod worm cannon_welder gas_mask pair_of_cannon_wheels block_armor_inspection_tool",
      "Le masque à gaz n'est pas décoratif.", "The gas mask is not decorative.", "x_culasses", 2, 5, "forge_3", "choix_forge_3")
    G(c, "x_radar", "Les filtres du radar", "Radar Filters", "create_radar", "radar_filter_item ident_filter_item target_filter_item radar_safe_zone_designator",
      "Ami, ennemi, mouton.", "Friend, foe, sheep.", "x_obus", 1)
    G(c, "x_enchant", "L'enchantement en usine", "Industrial Enchanting", "create_enchantment_industry",
      "enchanting_template super_enchanting_template super_experience_nugget experience_cake brass_affix_template crystal_affix_template apotheotic_affix_template",
      "Le gâteau d'expérience a un goût de travail bien fait.", "The experience cake tastes of a job well done.", "x_radar", 3, 4)


def _airs2(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    c.sec("L'équipage", "The Crew")
    G(c, "x_aero", "L'équipement de l'aéronaute", "The Aeronaut's Gear", "vs_clockwork",
      "aeronaut_boots aeronaut_jumpers screwdriver wide_propeller_blade extendon_hose universal_shaft_item wanderlite_cube wanderlite_matrix wanderwand",
      "On ne monte pas à bord en chaussons.", "No slippers on board.", (), 2, 4)
    c.a("x_pilote", "Le pilote automatique", "The Autopilot",
        ["computercraft:computer_advanced", "computercraft:monitor_advanced", "computercraft:wired_modem_full"], "x_aero", 3,
        "Tu choisis la destination. L'aéronef s'occupe du reste.|Trois programmes sont déjà installés dans tous les ordinateurs : airship-pilot (le pilote), airship-dashboard (le tableau de bord) et airship-music (la musique). Le plan de l'aéronef est dans ton dossier schematics : aeronef_steampunk_final.nbt.",
        "You pick the destination. The airship does the rest.|Three programs are already installed on every computer: airship-pilot, airship-dashboard and airship-music. The airship's blueprint is in your schematics folder: aeronef_steampunk_final.nbt.")


def _ordinateurs2(M, c):
    c.butin, c.choix = "butin_soleil_rare", "choix_soleil"
    c.sec("Les archives", "The Archives")
    G(c, "x_archives", "Imprimer et garder", "Print and Keep", "computercraft", "printed_pages printed_book",
      "Un programme imprimé ne plante jamais.", "A printed program never crashes.", (), 1)
    G(c, "x_coeurs", "Les cœurs surpuissants", "Overpowered Cores", "advancedperipherals",
      "computer_tool overpowered_weak_automata_core overpowered_end_automata_core overpowered_husbandry_automata_core",
      "La tortue ne demande plus la permission.", "The turtle no longer asks for permission.", "x_archives", 3)


def _stockage(M, c):
    c.butin, c.choix = "butin_equinoxe_rare", "choix_equinoxe"
    s = "sophisticatedbackpacks"
    c.sec("Toutes les améliorations du sac", "Every Backpack Upgrade")
    G(c, "x_sac", "Le sac intelligent", "The Clever Backpack", s,
      "feeding_upgrade advanced_feeding_upgrade advanced_pickup_upgrade advanced_magnet_upgrade advanced_refill_upgrade filter_upgrade advanced_filter_upgrade compacting_upgrade "
      "advanced_compacting_upgrade void_upgrade advanced_void_upgrade deposit_upgrade advanced_deposit_upgrade advanced_restock_upgrade advanced_tool_swapper_upgrade",
      "Il te nourrit, te recharge et jette les cailloux. Que demander de plus ?", "It feeds you, refills you and throws away the rocks. What more could you ask?", (), 2, 5)
    G(c, "x_sac_atelier", "L'atelier sur le dos", "A Workshop on Your Back", s,
      "crafting_upgrade stonecutter_upgrade smoking_upgrade blasting_upgrade auto_smelting_upgrade auto_smoking_upgrade auto_blasting_upgrade anvil_upgrade smithing_upgrade alchemy_upgrade "
      "advanced_alchemy_upgrade jukebox_upgrade advanced_jukebox_upgrade sleeping_upgrade",
      "L'enclume ne pèse rien. Ne pose pas de questions.", "The anvil weighs nothing. Don't ask questions.", "x_sac", 2, 5)
    G(c, "x_sac_extreme", "Les grandes réserves", "Deep Reserves", s,
      "stack_upgrade_starter_tier stack_upgrade_tier_2 stack_upgrade_tier_3 stack_upgrade_tier_4 stack_upgrade_omega_tier inception_upgrade everlasting_upgrade tank_upgrade battery_upgrade "
      "pump_upgrade advanced_pump_upgrade xp_pump_upgrade mob_catcher_upgrade advanced_mob_catcher_upgrade copper_backpack",
      "Un sac dans un sac dans un sac.", "A bag in a bag in a bag.", "x_sac_atelier", 3, 5)
    c.sec("Tiroirs et coffres améliorés", "Upgraded Drawers and Chests")
    G(c, "x_tiroirs", "Les améliorations de tiroir", "Drawer Upgrades", "storagedrawers",
      "copper_storage_upgrade gold_storage_upgrade obsidian_storage_upgrade emerald_storage_upgrade netherite_storage_upgrade one_stack_upgrade conversion_upgrade redstone_upgrade "
      "illumination_upgrade fill_level_upgrade balance_fill_upgrade portability_upgrade remote_upgrade hopper_upgrade magnet_upgrade pull_upgrade push_upgrade",
      "Cuivre, or, obsidienne, émeraude : toujours plus profond.", "Copper, gold, obsidian, emerald: ever deeper.", (), 2, 6)
    G(c, "x_cles", "Le trousseau du magasinier", "The Storekeeper's Keyring", "storagedrawers",
      "drawer_key quantify_key shroud_key personal_key priority_key suspend_key connection_key drawer_puller",
      "Huit clés, aucune n'ouvre de porte.", "Eight keys, none of which opens a door.", "x_tiroirs", 1, 4)
    G(c, "x_coffres", "Les améliorations de coffre", "Chest Upgrades", "sophisticatedstorage",
      "pickup_upgrade magnet_upgrade filter_upgrade feeding_upgrade compacting_upgrade void_upgrade smelting_upgrade smoking_upgrade blasting_upgrade crafting_upgrade stonecutter_upgrade "
      "compression_upgrade hopper_upgrade alchemy_upgrade jukebox_upgrade stack_upgrade_tier_1 stack_upgrade_tier_2 stack_upgrade_tier_3 stack_upgrade_tier_4 stack_upgrade_tier_5 "
      "stack_upgrade_omega_tier storage_tool paintbrush",
      "Un coffre qui trie, qui cuit et qui chante.", "A chest that sorts, cooks and sings.", "x_tiroirs", 3, 6)
