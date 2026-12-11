"""Voie de la Lune : les grandes magies (Ars Nouveau, Botania, Malum, Forbidden et Arcanus, Embers, Hexerei).
Les cles des quetes de la 0.6.0 sont gardees (memes taches, meme ordre). Voir quetes.py pour l'API."""


def ars_nouveau(M):
    c = M.chap("ars_nouveau", "lune", "Ars Nouveau", "Ars Nouveau", "ars_nouveau:novice_spell_book",
               "Sorts, glyphes, source, familiers et rituels : la magie qu'on écrit soi-même.",
               "Spells, glyphs, source, familiars and rituals: the magic you write yourself.")
    c.sec("Premiers sorts", "First Spells")
    c.a("grimoire", "Le grimoire du novice", "The Novice Spell Book", "ars_nouveau:novice_spell_book", (), 1,
        "Ton premier livre de sorts. Les pages sont encore presque vides.|Le livre « Worn Notebook » explique tout le mod.",
        "Your first spell book. The pages are still almost empty.|The \"Worn Notebook\" explains the whole mod.")
    c.a("carnet", "Le carnet usé", "The Worn Notebook", "ars_nouveau:worn_notebook", (), 0,
        "Tout Ars Nouveau, page après page.|Un livre et un peu de source suffisent pour le fabriquer.",
        "All of Ars Nouveau, page after page.|A book and a little source are enough to make it.")
    c.a("premier_sort", "Ton premier sort", "Your First Spell", M.t_check("J'ai lancé un sort", "I cast a spell"), "grimoire", 1,
        "Projectile, puis Dégâts : la plus simple des formules.|Ouvre le grimoire (touche C par défaut), assemble une forme puis un effet, et lance avec clic droit.",
        "Projectile, then Harm: the simplest formula.|Open the book (C by default), combine a form then an effect, and cast with right-click.",
        icon="ars_nouveau:glyph_projectile")
    c.a("gemme", "Les gemmes de source", "Source Gems", ("ars_nouveau:source_gem", 8), (), 1,
        "De l'améthyste imprégnée de magie.|L'imprégnation se fait dans la chambre d'imprégnation.",
        "Amethyst steeped in magic.|Imbuing is done in the imbuement chamber.")
    c.a("chambre", "La chambre d'imprégnation", "The Imbuement Chamber", "ars_nouveau:imbuement_chamber", "gemme", 1,
        "Elle charge les objets de source.", "It charges items with source.")
    c.a("table", "La table du scribe", "The Scribe's Table", "ars_nouveau:scribes_table", "grimoire", 1,
        "Pour fabriquer de nouveaux glyphes et enrichir tes sorts.", "To make new glyphs and enrich your spells.")
    c.a("glyphes", "De nouveaux glyphes", "New Glyphs", ["ars_nouveau:glyph_break", "ars_nouveau:glyph_touch", "ars_nouveau:glyph_self"], "table", 1,
        "Casser, toucher, se viser soi-même : chaque glyphe ajoute un mot à ta magie.",
        "Break, touch, target yourself: each glyph adds a word to your magic.")
    c.sec("La source", "Source")
    c.a("jarre", "La jarre de source", "The Source Jar", "ars_nouveau:source_jar", "gemme", 1,
        "La source se stocke ici, prête à servir.", "Source is stored here, ready to use.")
    c.a("sourcelink", "Un lien de source", "A Sourcelink", "ars_nouveau:agronomic_sourcelink", "jarre", 1,
        "Les plantes qui poussent autour produisent de la source.", "Plants growing around it produce source.")
    c.a("volcanique", "Le lien volcanique", "The Volcanic Sourcelink", "ars_nouveau:volcanic_sourcelink", "sourcelink", 1,
        "Il brûle du bois et du charbon pour faire de la source.", "It burns wood and coal to make source.")
    c.a("autres_liens", "Mycélien et alchimique", "Mycelial and Alchemical", ["ars_nouveau:mycelial_sourcelink", "ars_nouveau:alchemical_sourcelink"], "sourcelink", 1,
        "La nourriture et les potions deviennent de la source.", "Food and potions become source.", opt=True)
    c.a("relais", "Le relais de source", "The Source Relay", ("ars_nouveau:relay", 2), "jarre", 1,
        "La source voyage d'une jarre à l'autre.", "Source travels from jar to jar.")
    c.a("baies", "Les baies de source", "Sourceberries", ("ars_nouveau:sourceberry_bush", 4), (), 1,
        "Des baies qui rendent un peu de mana. Elles poussent près des arbres d'archibois.",
        "Berries that restore a little mana. They grow near archwood trees.", opt=True)
    c.sec("La grande magie", "Greater Magic")
    c.a("appareil", "L'appareil d'enchantement", "The Enchanting Apparatus", ["ars_nouveau:enchanting_apparatus", ("ars_nouveau:arcane_pedestal", 4)],
        ["chambre", "jarre"], 2, "Des socles autour, un objet au centre : la grande magie commence.",
        "Pedestals around, an item in the middle: greater magic begins.")
    c.a("grimoire2", "Le grimoire de l'apprenti", "The Apprentice Spell Book", "ars_nouveau:apprentice_spell_book", "appareil", 2,
        "Des sorts plus longs, plus puissants.", "Longer, more powerful spells.")
    c.a("robe", "La tenue du sorcier", "The Sorcerer's Outfit", ["ars_nouveau:sorcerer_hood", "ars_nouveau:sorcerer_robes"], "appareil", 1,
        "Plus de source, plus vite rechargée. Et c'est élégant.", "More source, recharged faster. And it's elegant.")
    c.a("anneaux", "Anneaux et amulettes", "Rings and Amulets", ["ars_nouveau:ring_of_lesser_discount", "ars_nouveau:amulet_of_mana_boost"], "appareil", 1,
        "Des bijoux qui allègent le coût de tes sorts.", "Jewellery that eases the cost of your spells.")
    c.a("epee", "L'épée de l'enchanteur", "The Enchanter's Sword", "ars_nouveau:enchanters_sword", "appareil", 1,
        "Une épée qui lance un sort à chaque coup.", "A sword that casts a spell with every hit.", opt=True)
    c.a("miroir", "Le miroir de l'enchanteur", "The Enchanter's Mirror", "ars_nouveau:enchanters_mirror", "appareil", 1,
        "Un sort que tu lances sur toi, en un clic.", "A spell you cast on yourself, in one click.", opt=True)
    c.a("ceinture", "La ceinture de lévitation", "The Belt of Levitation", "ars_nouveau:belt_of_levitation", "anneaux", 1,
        "Accroupis-toi en l'air et tu restes suspendu.", "Crouch in mid-air and you stay suspended.", opt=True)
    c.a("tourelle", "La tourelle à sorts", "The Spell Turret", "ars_nouveau:basic_spell_turret", "appareil", 1,
        "Elle lance ton sort à chaque signal de redstone.", "It casts your spell on every redstone signal.")
    c.a("grimoire3", "Le grimoire de l'archimage", "The Archmage Spell Book", "ars_nouveau:archmage_spell_book", "grimoire2", 3,
        "Le livre des plus grands mages. La lune elle-même t'écoute.", "The book of the greatest mages. The moon itself listens to you.")
    c.sec("Les compagnons", "Companions")
    c.a("familier", "Un compagnon : le Starbuncle", "A Companion: the Starbuncle", "ars_nouveau:starbuncle_charm", "appareil", 1,
        "Un petit être tout doux qui transporte les objets d'un coffre à l'autre.",
        "A soft little creature that carries items from chest to chest.")
    c.a("wixie", "Un compagnon : la Wixie", "A Companion: the Wixie", "ars_nouveau:wixie_charm", "familier", 1,
        "Elle fabrique des objets et des potions toute seule.", "She crafts items and potions by herself.")
    c.a("drygmy", "Un compagnon : le Drygmy", "A Companion: the Drygmy", "ars_nouveau:drygmy_charm", "familier", 1,
        "Il récolte le butin des animaux et des monstres sans leur faire de mal.", "It gathers loot from animals and monsters without hurting them.")
    c.a("whirlisprig", "Un compagnon : le Whirlisprig", "A Companion: the Whirlisprig", "ars_nouveau:whirlisprig_charm", "familier", 1,
        "Il fait pousser les plantes autour de lui, et produit de la source.", "It makes plants grow around it, and produces source.")
    c.a("golem", "Un compagnon : le golem d'améthyste", "A Companion: the Amethyst Golem", "ars_nouveau:amethyst_golem_charm", "familier", 1,
        "Il récolte les géodes d'améthyste à ta place.", "It harvests amethyst geodes for you.", opt=True)
    c.a("bookwyrm", "Le lutrin du bookwyrm", "The Bookwyrm Lectern", ["ars_nouveau:bookwyrm_charm", "ars_nouveau:storage_lectern"], "familier", 1,
        "Un petit dragon bibliothécaire qui range tes coffres.", "A little librarian dragon that sorts your chests.", opt=True)
    c.sec("Rituels et Wildens", "Rituals and Wildens")
    c.a("brasero", "Le brasero rituel", "The Ritual Brazier", "ars_nouveau:ritual_brazier", "appareil", 2,
        "Les rituels changent le temps, la nuit, les saisons.", "Rituals change the weather, the night, the seasons.")
    c.a("rituel_lune", "Le rituel de la chute de la lune", "The Moonfall Ritual", "ars_nouveau:ritual_moonfall", "brasero", 1,
        "La nuit tombe d'un coup. Un rituel taillé pour la Voie de la Lune.", "Night falls at once. A ritual made for the Path of the Moon.")
    c.a("rituel_vol", "Le rituel de vol", "The Flight Ritual", "ars_nouveau:ritual_flight", "brasero", 1,
        "Autour du brasero, tu voles.", "Around the brazier, you fly.", opt=True)
    c.a("wildens", "Les Wildens", "The Wildens", [("ars_nouveau:wilden_horn", 2), ("ars_nouveau:wilden_spike", 2), ("ars_nouveau:wilden_wing", 2)], "brasero", 1,
        "Des créatures sauvages de la forêt. Leurs restes servent aux rituels.", "Wild creatures of the forest. Their remains are used in rituals.")
    c.a("chimere", "La chimère sauvage", "The Wilden Chimera", M.kill("ars_nouveau:wilden_boss", 1, "ars_nouveau:wilden_tribute"), "wildens", 3,
        "Un rituel l'invoque, et elle ne se laisse pas faire. Son tribut est un trésor.",
        "A ritual summons it, and it won't go quietly. Its tribute is a treasure.")
    c.a("elemental", "Ars Elemental", "Ars Elemental", ["ars_elemental:fire_focus", "ars_elemental:mark_of_mastery"], "grimoire3", 2,
        "Feu, eau, air, terre : un focus par élément, et la marque des maîtres.", "Fire, water, air, earth: a focus for each element, and the mark of mastery.", opt=True)
    return c


def botania(M):
    c = M.chap("botania", "lune", "Botania", "Botania", "botania:lexicon",
               "La magie des fleurs : le mana, les fleurs fonctionnelles, le chemin vers Alfheim et le gardien de Gaïa.",
               "The magic of flowers: mana, functional flowers, the road to Alfheim and the Gaia Guardian.")
    c.sec("Les fleurs", "Flowers")
    c.a("lexique", "Le Lexica Botania", "The Lexica Botania", "botania:lexicon", (), 1,
        "Le livre qui explique tout Botania. Lis-le, vraiment.", "The book that explains all of Botania. Read it, really.")
    c.a("petales", "Des pétales", "Petals", M.t_tag("botania:petals", 16, "botania:white_petal", "16 pétales mystiques", "16 mystical petals"), (), 1,
        "Les fleurs mystiques poussent partout. Avec de la poudre d'os, elles donnent des pétales.",
        "Mystical flowers grow everywhere. With bone meal, they give petals.")
    c.a("apothicaire", "L'apothicaire à pétales", "The Petal Apothecary", "botania:apothecary_default", "petales", 1,
        "Rempli d'eau, il transforme les pétales en fleurs fonctionnelles.", "Filled with water, it turns petals into functional flowers.")
    c.a("baguette", "La baguette de la forêt", "The Wand of the Forest", "botania:twig_wand", "apothicaire", 1,
        "L'outil qui relie les fleurs, les diffuseurs et les bassins.", "The tool that links flowers, spreaders and pools.")
    c.a("marguerite", "La marguerite pure", "The Pure Daisy", "botania:pure_daisy", "apothicaire", 1,
        "Pose de la pierre et du bois autour : ils deviennent de la roche et du bois vivants.",
        "Place stone and wood around it: they become livingrock and livingwood.")
    c.a("vivant", "Roche et bois vivants", "Livingrock and Livingwood", [("botania:livingrock", 16), ("botania:livingwood_log", 16)], "marguerite", 1,
        "Les matériaux de base de Botania.", "Botania's base materials.")
    c.a("fleur", "Une fleur qui produit du mana", "A Mana-Making Flower", "botania:endoflame", "apothicaire", 1,
        "L'endoflamme brûle du combustible pour faire du mana.", "The Endoflame burns fuel to make mana.")
    c.a("hydroangeas", "L'hydroangée", "The Hydroangeas", "botania:hydroangeas", "fleur", 1,
        "Elle boit l'eau autour d'elle et la change en mana.", "It drinks the water around it and turns it into mana.", opt=True)
    c.a("gourmaryllis", "La gourmaryllis", "The Gourmaryllis", "botania:gourmaryllis", "fleur", 1,
        "Une fleur gourmande : plus tu varies sa nourriture, plus elle donne.", "A greedy flower: the more you vary its food, the more it gives.")
    c.a("rosa", "La rosa arcana", "The Rosa Arcana", "botania:rosa_arcana", "fleur", 1,
        "Elle boit ton expérience pour faire du mana.", "It drinks your experience to make mana.", opt=True)
    c.sec("Le mana", "Mana")
    c.a("diffuseur", "Le diffuseur de mana", "The Mana Spreader", "botania:mana_spreader", "vivant", 1,
        "Il envoie le mana en rayons.", "It sends mana in beams.")
    c.a("bassin", "Le bassin de mana", "The Mana Pool", "botania:mana_pool", "vivant", 2,
        "Le cœur de toute installation de Botania.", "The heart of every Botania setup.")
    c.a("manasteel", "L'acier de mana", "Manasteel", ("botania:manasteel_ingot", 8), "bassin", 1,
        "Du fer trempé dans le mana.", "Iron dipped in mana.")
    c.a("outils_mana", "Les outils en acier de mana", "Manasteel Tools", ["botania:manasteel_pick", "botania:manasteel_sword"], "manasteel", 1,
        "Ils se réparent tout seuls avec le mana que tu portes.", "They repair themselves with the mana you carry.")
    c.a("tablette", "La tablette de mana", "The Mana Tablet", "botania:mana_tablet", "manasteel", 1,
        "Un bassin dans ta poche.", "A pool in your pocket.")
    c.a("perle", "Perle et diamant de mana", "Mana Pearl and Diamond", ["botania:mana_pearl", "botania:mana_diamond"], "manasteel", 1,
        "Des pierres chargées de magie.", "Stones charged with magic.")
    c.a("etincelles", "Les étincelles", "Sparks", ("botania:spark", 2), "perle", 1,
        "Le mana saute d'un bassin à l'autre, sans rayon.", "Mana jumps from pool to pool, without beams.")
    c.a("tissu", "Le tissu de mana", "Manaweave", ("botania:manaweave_cloth", 4), "manasteel", 1,
        "Pour la robe des mages de Botania.", "For the robe of Botania's mages.", opt=True)
    c.sec("Les fleurs utiles", "Useful Flowers")
    c.a("amarante", "L'amarante jade", "The Jaded Amaranthus", "botania:jaded_amaranthus", "bassin", 1,
        "Elle fait pousser d'autres fleurs autour d'elle.", "It grows other flowers around it.", opt=True)
    c.a("agricarnation", "L'agricarnation", "The Agricarnation", "botania:agricarnation", "bassin", 1,
        "Les cultures autour poussent plus vite.", "Crops around it grow faster.")
    c.a("hopperhock", "Le hopperhock", "The Hopperhock", "botania:hopperhock", "bassin", 1,
        "Il ramasse les objets au sol et les range.", "It picks up items from the ground and stores them.", opt=True)
    c.a("clayconia", "La clayconia", "The Clayconia", "botania:clayconia", "bassin", 1,
        "Le sable devient argile.", "Sand becomes clay.", opt=True)
    c.sec("Les runes et la terre", "Runes and Terra")
    c.a("autel", "L'autel runique", "The Runic Altar", "botania:runic_altar", "perle", 2,
        "Pour graver les runes des éléments.", "To carve the runes of the elements.")
    c.a("runes", "Les quatre éléments", "The Four Elements", ["botania:rune_water", "botania:rune_fire", "botania:rune_earth", "botania:rune_air"], "autel", 2,
        "Eau, feu, terre, air. La base de toute la magie runique.", "Water, fire, earth, air. The base of all runic magic.")
    c.a("saisons", "Les runes des saisons", "The Runes of the Seasons", ["botania:rune_spring", "botania:rune_summer", "botania:rune_autumn", "botania:rune_winter"],
        "runes", 1, "Printemps, été, automne, hiver. Le cycle de l'équinoxe gravé dans la pierre.",
        "Spring, summer, autumn, winter. The equinox cycle carved in stone.")
    c.a("rune_mana", "La rune du mana", "The Rune of Mana", "botania:rune_mana", "runes", 1,
        "La rune de la magie pure.", "The rune of pure magic.")
    c.a("plaque", "La plaque d'agglomération", "The Terrestrial Agglomeration Plate", "botania:terra_plate", "rune_mana", 1,
        "Sur elle, trois matériaux fusionnent sous un torrent de mana.", "On it, three materials fuse under a torrent of mana.")
    c.a("terrasteel", "L'acier de terre", "Terrasteel", "botania:terrasteel_ingot", "runes", 3,
        "Sur la plaque d'agglomération terrestre, trois matériaux fusionnent sous un torrent de mana.",
        "On the terrestrial agglomeration plate, three materials fuse under a torrent of mana.")
    c.a("orechid", "L'orchidée à minerais", "The Orechid", "botania:orechid", "terrasteel", 1,
        "Elle change la pierre en minerais. Avec beaucoup de mana.", "It turns stone into ores. With lots of mana.")
    c.a("lame_terre", "La lame de terre", "The Terra Blade", "botania:terra_sword", "terrasteel", 2,
        "Une épée qui lance des rayons verts.", "A sword that fires green beams.")
    c.a("pioche_terre", "La pioche de terre", "The Terra Shatterer", "botania:terra_pick", "terrasteel", 2,
        "Plus tu lui donnes de mana, plus elle creuse large.", "The more mana you give it, the wider it digs.")
    c.sec("Alfheim et Gaïa", "Alfheim and Gaia")
    c.a("alfheim", "Le portail d'Alfheim", "The Portal to Alfheim", "botania:alfheim_portal", "terrasteel", 2,
        "Les elfes acceptent les échanges... à leurs conditions.", "The elves accept trades... on their terms.")
    c.a("reverie", "Le bois de rêve", "Dreamwood", ("botania:dreamwood", 16), "alfheim", 1,
        "Le bois des elfes, plus léger que l'air.", "Elven wood, lighter than air.")
    c.a("elementium", "L'elementium", "Elementium", ("botania:elementium_ingot", 8), "alfheim", 1,
        "Le métal des elfes.", "The metal of the elves.")
    c.a("poussiere_fee", "Poussière de fée et pierre de dragon", "Pixie Dust and Dragonstone", ["botania:pixie_dust", "botania:dragonstone"], "alfheim", 1,
        "Les trésors que les elfes échangent.", "The treasures the elves trade.")
    c.a("armure_elfe", "L'armure en elementium", "Elementium Armour",
        ["botania:elementium_helmet", "botania:elementium_chestplate", "botania:elementium_leggings", "botania:elementium_boots"], "elementium", 1,
        "Des fées surgissent quand on te frappe.", "Pixies appear when you get hit.", opt=True)
    c.a("diademe", "Le diadème de vol", "The Flügel Tiara", "botania:flight_tiara", "poussiere_fee", 2,
        "Des ailes d'ange, et le ciel est à toi.", "Angel wings, and the sky is yours.")
    c.a("gaia", "Le gardien de Gaïa", "The Gaia Guardian", M.kill("botania:doppleganger", 1, "botania:gaia_ingot"), "elementium", 4,
        "L'épreuve ultime de Botania : affronter ton propre reflet. Viens bien préparé.",
        "Botania's ultimate trial: facing your own reflection. Come well prepared.")
    return c


def malum(M):
    c = M.chap("malum", "lune", "Malum", "Malum", "malum:encyclopedia_arcana",
               "Âmes et esprits : la magie sombre qui se récolte sur les créatures.",
               "Souls and spirits: the dark magic harvested from creatures.", True)
    c.sec("Les esprits", "Spirits")
    c.a("faux", "La faux grossière", "The Crude Scythe", "malum:crude_scythe", (), 1,
        "Une faux qui libère l'esprit des créatures.|Les monstres tués à la faux laissent des esprits.",
        "A scythe that frees the spirit of creatures.|Monsters killed with the scythe leave spirits.")
    c.a("encyclopedie", "L'encyclopédie arcanique", "The Encyclopedia Arcana", "malum:encyclopedia_arcana", (), 0,
        "Tout Malum, de la faux aux rituels.", "All of Malum, from the scythe to the rituals.")
    c.a("esprits", "Des esprits", "Spirits", [M.t_tag("malum:aspected_spirits", 16, "malum:sacred_spirit", "16 esprits", "16 spirits")], "faux", 1,
        "Sacrés, sinistres, aériens, terrestres... Chaque créature a le sien.", "Sacred, wicked, aerial, earthen... Every creature has its own.")
    c.a("pierre_ame", "La pierre d'âme", "Soulstone", ("malum:processed_soulstone", 8), (), 1,
        "Une pierre qui garde un écho des morts.|On la trouve sous terre, en veines sombres.",
        "A stone that keeps an echo of the dead.|It is found underground, in dark veins.")
    c.a("charbon", "Le charbon arcanique", "Arcane Charcoal", ("malum:arcane_charcoal", 8), "runewood", 1,
        "Du bois runique brûlé. Il brûle longtemps.", "Burnt runewood. It burns for a long time.")
    c.a("autel", "L'autel des esprits", "The Spirit Altar", "malum:spirit_altar", "esprits", 2,
        "Il infuse les esprits dans la matière.", "It infuses spirits into matter.")
    c.a("runewood", "Le bois runique", "Runewood", ("malum:runewood_log", 16), (), 1,
        "Un arbre qui pousse près des esprits.", "A tree that grows near spirits.")
    c.a("tissu", "Le tissu d'esprit", "Spirit Fabric", ("malum:spirit_fabric", 4), "autel", 1,
        "Pour les sacs et les robes des chasseurs d'âmes.", "For the pouches and robes of soul hunters.")
    c.a("bourse", "La bourse à esprits", "The Spirit Pouch", "malum:spirit_pouch", "tissu", 1,
        "Les esprits y vont tout seuls.", "Spirits go into it by themselves.")
    c.sec("Les métaux", "Metals")
    c.a("acier", "L'acier imprégné d'âme", "Soul-Stained Steel", ("malum:soul_stained_steel_ingot", 4), "autel", 1,
        "Un métal qui garde un peu de chaque âme.", "A metal that keeps a little of every soul.")
    c.a("or", "L'or sacré", "Hallowed Gold", ("malum:hallowed_gold_ingot", 4), "autel", 1,
        "Un or béni par les esprits.", "Gold blessed by spirits.")
    c.a("jarre", "La jarre à esprits", "The Spirit Jar", "malum:spirit_jar", "or", 1,
        "Pour garder les esprits sous la main.", "To keep spirits at hand.")
    c.a("faux_acier", "La faux en acier d'âme", "The Soul-Stained Steel Scythe", "malum:soul_stained_steel_scythe", "acier", 1,
        "Plus tranchante, plus d'esprits.", "Sharper, more spirits.")
    c.a("chasseur", "La tenue du chasseur d'âmes", "The Soul Hunter's Outfit", ["malum:soul_hunter_cloak", "malum:soul_hunter_robe"], "tissu", 1,
        "Plus d'esprits, et une âme plus solide.", "More spirits, and a sturdier soul.", opt=True)
    c.a("armure", "L'armure en acier d'âme", "Soul-Stained Steel Armour", ["malum:soul_stained_steel_helmet", "malum:soul_stained_steel_chestplate"], "acier", 1,
        "Elle protège le corps et l'âme.", "It protects body and soul.", opt=True)
    c.sec("Rituels et transmutation", "Rituals and Transmutation")
    c.a("creuset", "Le creuset des esprits", "The Spirit Crucible", "malum:spirit_crucible", ["acier", "or"], 2,
        "Il améliore les objets avec les esprits.", "It improves items with spirits.")
    c.a("catalyseur", "Le catalyseur", "The Spirit Catalyzer", "malum:spirit_catalyzer", "creuset", 1,
        "Il accélère le creuset.", "It speeds up the crucible.")
    c.a("diapason", "Le diapason", "The Tuning Fork", "malum:tuning_fork", "creuset", 1,
        "Pour accorder le creuset et ses enchantements.", "To tune the crucible and its enchantments.")
    c.a("plinthe", "La plinthe rituelle", "The Ritual Plinth", "malum:ritual_plinth", "autel", 2,
        "Des esprits autour, une fiole au centre : le rituel prend forme.", "Spirits around, a vial in the middle: the ritual takes shape.")
    c.a("totem", "Le bâton totémique", "The Totemic Staff", "malum:totemic_staff", "autel", 1,
        "Grave des esprits dans les totems de bois runique pour des effets autour de toi.",
        "Carve spirits into runewood totems for effects around you.")
    c.a("etabli_runes", "L'établi runique", "The Runic Workbench", "malum:runic_workbench", "creuset", 1,
        "Pour graver les runes qui renforcent ton corps.", "To carve runes that strengthen your body.")
    c.a("anneau", "Les anneaux", "Rings", ["malum:gilded_ring", "malum:ring_of_esoteric_spoils"], "or", 1,
        "Des bijoux qui changent ce que les esprits te donnent.", "Jewellery that changes what spirits give you.", opt=True)
    c.a("rituel", "Le bloc d'acier d'âme", "The Block of Soul-Stained Steel", "malum:block_of_soul_stained_steel", "creuset", 3,
        "Neuf lingots chargés d'âmes. Tu maîtrises la magie des esprits.", "Nine soul-charged ingots. You master the magic of spirits.")
    c.a("ether", "La poussière d'hexe", "Hex Ash", ("malum:hex_ash", 8), "autel", 1,
        "Une cendre maudite, utile aux sorts les plus sombres.", "A cursed ash, useful for the darkest spells.", opt=True)
    c.a("etain", "Le plomb malin", "Malignant Lead", ("malum:malignant_lead", 4), "rituel", 2,
        "Un métal qui semble vivant.", "A metal that seems alive.")
    c.a("etain_malin", "L'étain malin", "Malignant Pewter", ("malum:malignant_pewter_ingot", 4), "etain", 2,
        "L'alliage le plus avancé de Malum.", "Malum's most advanced alloy.")
    c.a("forteresse", "L'armure de la forteresse maligne", "The Malignant Stronghold Armour",
        ["malum:malignant_stronghold_helmet", "malum:malignant_stronghold_chestplate", "malum:malignant_stronghold_leggings", "malum:malignant_stronghold_boots"],
        "etain_malin", 3,
        "Une armure qui se nourrit des âmes que tu prends.", "Armour that feeds on the souls you take.")
    c.a("ombre", "L'esprit de l'ombre", "The Umbral Spirit", "malum:umbral_spirit", "etain_malin", 3,
        "L'esprit le plus rare, venu de nulle part.", "The rarest spirit, come from nowhere.", opt=True)
    return c


def forbidden(M):
    c = M.chap("forbidden", "lune", "Forbidden et Arcanus", "Forbidden and Arcanus", "forbidden_arcanus:hephaestus_forge",
               "Forges anciennes, reliques, âmes en bouteille et métaux interdits.",
               "Ancient forges, relics, bottled souls and forbidden metals.", True)
    c.sec("Les cristaux", "Crystals")
    c.a("cristal", "Le cristal arcanique", "Arcane Crystal", ("forbidden_arcanus:arcane_crystal", 4), (), 1,
        "Un cristal qui pulse doucement, caché dans la roche.", "A softly pulsing crystal, hidden in the rock.")
    c.a("livre", "Le Forbiddenmicon", "The Forbiddenmicon", M.t_check("J'ai lu", "I've read it"), (), 0,
        "Le grimoire du mod. Ses pages se lisent avec prudence.", "The mod's grimoire. Read its pages with care.", icon="forbidden_arcanus:arcane_crystal")
    c.a("poussiere", "La poussière arcanique", "Arcane Crystal Dust", ("forbidden_arcanus:arcane_crystal_dust", 8), "cristal", 1,
        "Broyé, le cristal devient poudre de magie.", "Crushed, the crystal becomes magic powder.")
    c.a("runes", "Les runes", "Runes", ("forbidden_arcanus:rune", 4), (), 1,
        "Des pierres gravées qui se trouvent dans les profondeurs.", "Carved stones found in the depths.")
    c.a("mundabitur", "La poussière de mundabitur", "Mundabitur Dust", ("forbidden_arcanus:mundabitur_dust", 4), "poussiere", 1,
        "Jetée sur certains blocs, elle les transforme.", "Thrown on certain blocks, it transforms them.")
    c.a("pierre_noire", "La pierre sombre", "Darkstone", ("forbidden_arcanus:darkstone", 16), (), 1,
        "Une roche noire des profondeurs, au cœur des constructions du mod.", "A black rock from the depths, at the heart of the mod's builds.")
    c.sec("La forge", "The Forge")
    c.a("forge", "La forge d'Héphaïstos", "The Hephaestus Forge", "forbidden_arcanus:hephaestus_forge", ["poussiere", "runes"], 2,
        "Une forge où les dieux eux-mêmes auraient travaillé.|Elle sert aux rituels de transformation.",
        "A forge where the gods themselves might have worked.|It is used for transformation rituals.")
    c.a("deorum", "Le deorum", "Deorum", ("forbidden_arcanus:deorum_ingot", 4), "forge", 1,
        "Un or divin, forgé dans les rituels.", "A divine gold, forged in rituals.")
    c.a("clibano", "Le four de Clibano", "The Clibano Furnace", "forbidden_arcanus:clibano_core", "deorum", 1,
        "Un four alimenté aux âmes.", "A furnace fuelled by souls.")
    c.a("piedestal", "Le piédestal magnétisé", "The Magnetized Pedestal", ("forbidden_arcanus:magnetized_darkstone_pedestal", 4), "forge", 1,
        "Autour de la forge, ils portent les ingrédients du rituel.", "Around the forge, they hold the ritual's ingredients.")
    c.a("forge2", "La forge de palier 2", "The Tier 2 Forge", M.t_check("Ma forge est au palier 2", "My forge is tier 2"), "forge", 2,
        "Plus de rituels, plus d'essences.", "More rituals, more essences.", icon="forbidden_arcanus:hephaestus_forge")
    c.a("marteau", "Le marteau de forgeron", "The Blacksmith Gavel", "forbidden_arcanus:reinforced_deorum_blacksmith_gavel", "deorum", 1,
        "Pour donner des modificateurs aux outils.", "To give modifiers to tools.")
    c.a("outils_deorum", "Les outils renforcés", "Reinforced Tools", ["forbidden_arcanus:reinforced_deorum_pickaxe", "forbidden_arcanus:reinforced_deorum_sword"], "marteau", 1,
        "Des outils divins, presque indestructibles.", "Divine tools, almost indestructible.", opt=True)
    c.a("stellarite", "La stellarite", "Stellarite", "forbidden_arcanus:stellarite_piece", "forge", 3,
        "Un éclat d'étoile, tombé il y a très longtemps.", "A shard of star, fallen long ago.")
    c.sec("Âmes et reliques", "Souls and Relics")
    c.a("ame", "L'âme", "A Soul", "forbidden_arcanus:soul", "cristal", 1,
        "Les âmes perdues errent dans le Nether. On peut les attraper.", "Lost souls wander the Nether. They can be caught.")
    c.a("extracteur", "L'extracteur d'âme", "The Soul Extractor", "forbidden_arcanus:soul_extractor", "ame", 1,
        "Pour récupérer les âmes prisonnières du sable des âmes.", "To recover souls trapped in soul sand.")
    c.a("ame_enchantee", "L'âme enchantée", "The Enchanted Soul", "forbidden_arcanus:enchanted_soul", "extracteur", 1,
        "Une âme rendue à la lumière.", "A soul returned to the light.")
    c.a("bouteille", "La bouteille auréale", "The Aureal Bottle", "forbidden_arcanus:aureal_bottle", "ame_enchantee", 1,
        "Elle soigne et purifie.", "It heals and purifies.", opt=True)
    c.a("crane", "Le crâne d'obsidienne", "The Obsidian Skull", "forbidden_arcanus:obsidian_skull", "pierre_noire", 1,
        "Porté, il protège du feu et de la lave.", "Worn, it protects from fire and lava.")
    c.a("crane_eternel", "Le crâne d'obsidienne éternel", "The Eternal Obsidian Skull", "forbidden_arcanus:eternal_obsidian_skull", "crane", 2,
        "Il ne s'use jamais.", "It never wears out.", opt=True)
    c.a("orbe_vol", "L'orbe de vol", "The Orb of Temporary Flight", "forbidden_arcanus:orb_of_temporary_flight", "forge2", 1,
        "Quelques minutes de vol, d'une simple pression.", "A few minutes of flight, at a single touch.")
    c.a("attrapeur", "L'attrape-quantique", "The Quantum Catcher", "forbidden_arcanus:quantum_catcher", "forge2", 1,
        "Il enferme une créature pour la libérer ailleurs.", "It traps a creature to release it elsewhere.")
    c.a("utrem", "La jarre d'utrem", "The Utrem Jar", "forbidden_arcanus:utrem_jar", "forge2", 1,
        "Une jarre qui garde un liquide pour toujours.", "A jar that keeps a liquid forever.", opt=True)
    c.a("etoile_noire", "L'étoile noire du Nether", "The Dark Nether Star", "forbidden_arcanus:dark_nether_star", "stellarite", 3,
        "Une étoile du Nether corrompue par la nuit.", "A Nether star corrupted by the night.")
    c.a("draco", "L'armure Draco Arcanus", "The Draco Arcanus Armour",
        ["forbidden_arcanus:draco_arcanus_helmet", "forbidden_arcanus:draco_arcanus_chestplate", "forbidden_arcanus:draco_arcanus_leggings",
         "forbidden_arcanus:draco_arcanus_boots"], "etoile_noire", 4,
        "Des écailles de dragon arcanique. L'armure ultime des arts interdits.", "Arcane dragon scales. The ultimate armour of the forbidden arts.")
    c.a("orchidee", "L'orchidée dorée", "The Golden Orchid", "forbidden_arcanus:golden_orchid_seeds", "forge", 1,
        "Une fleur rare qui donne des pépites de deorum.", "A rare flower that gives deorum nuggets.", opt=True)
    c.a("edelwood", "Le bois d'edel", "Edelwood", ("forbidden_arcanus:edelwood_log", 8), "cristal", 1,
        "Un arbre creux où logent les vers luisants.", "A hollow tree where glow worms live.", opt=True)
    return c


def embers(M):
    c = M.chap("embers", "lune", "Embers", "Embers", "embers:ember_crystal",
               "L'énergie des braises anciennes, héritée d'une civilisation disparue.",
               "The power of ancient embers, inherited from a vanished civilisation.", True)
    c.sec("Les braises", "Embers")
    c.a("codex", "Le codex ancien", "The Ancient Codex", "embers:ancient_codex", (), 0,
        "Le savoir des nains, rangé par chapitres.", "The knowledge of the dwarves, sorted into chapters.")
    c.a("eclat", "Les éclats de braise", "Ember Shards", ("embers:ember_shard", 8), (), 1,
        "De petits cristaux chauds, trouvés dans les ruines et dans le minerai de braise.",
        "Small warm crystals, found in ruins and in ember ore.")
    c.a("caminite", "La caminite", "Caminite", ("embers:caminite_brick", 16), (), 1,
        "L'argile qui résiste à la chaleur des braises.", "The clay that withstands the heat of embers.")
    c.a("plomb", "Le plomb", "Lead", ("embers:lead_ingot", 8), (), 1,
        "Un métal lourd, gris, partout dans les machines naines.", "A heavy grey metal, everywhere in dwarven machines.")
    c.a("activateur", "L'activateur de braises", "The Ember Activator", "embers:ember_activator", ["eclat", "caminite"], 2,
        "Il libère l'énergie des cristaux.", "It releases the crystals' energy.")
    c.a("emetteur", "Émetteur et récepteur", "Emitter and Receiver", ["embers:ember_emitter", "embers:ember_receiver"], "activateur", 1,
        "La braise voyage en rayons d'une machine à l'autre.", "Ember travels in beams from machine to machine.")
    c.a("foreuse", "La foreuse à braises", "The Ember Bore", "embers:ember_bore", "activateur", 1,
        "Elle creuse les profondeurs et en tire des éclats de braise.", "It digs the depths and draws out ember shards.")
    c.a("cellule", "La cellule de cuivre", "The Copper Cell", "embers:copper_cell", "emetteur", 1,
        "Pour garder la braise en réserve.", "To keep ember in reserve.")
    c.sec("Le métal", "Metal")
    c.a("fondoir", "Le fondoir", "The Melter", "embers:melter", "activateur", 1,
        "Les minerais deviennent du métal liquide.", "Ores become liquid metal.")
    c.a("emboutisseuse", "L'emboutisseuse", "The Stamper", "embers:stamper", "fondoir", 1,
        "Le métal liquide prend forme.", "Liquid metal takes shape.")
    c.a("melangeur", "La centrifugeuse à mélange", "The Mixer Centrifuge", "embers:mixer_centrifuge", "fondoir", 1,
        "Deux métaux liquides deviennent un alliage.", "Two liquid metals become an alloy.")
    c.a("dawnstone", "La pierre d'aube", "Dawnstone", ("embers:dawnstone_ingot", 8), "emboutisseuse", 2,
        "Un alliage couleur de lever du jour. Même la Lune a besoin d'un peu d'aube.",
        "An alloy the colour of sunrise. Even the Moon needs a little dawn.")
    c.a("marteau", "Le marteau du bricoleur", "The Tinker's Hammer", "embers:tinker_hammer", "emboutisseuse", 1,
        "Pour améliorer les outils avec des braises.", "To improve tools with embers.")
    c.a("enclume", "L'enclume de pierre d'aube", "The Dawnstone Anvil", "embers:dawnstone_anvil", "dawnstone", 1,
        "Pour réparer et améliorer, à coups de marteau.", "To repair and improve, hammer stroke by hammer stroke.")
    c.a("outils_aube", "Les outils de pierre d'aube", "Dawnstone Tools", ["embers:dawnstone_pickaxe", "embers:dawnstone_sword"], "dawnstone", 1,
        "Légers, solides, et ils brillent un peu.", "Light, sturdy, and they glow a little.", opt=True)
    c.a("cristal", "Le cristal de braise", "Ember Crystal", ("embers:ember_crystal", 4), "dawnstone", 3,
        "Un cristal plein de chaleur ancienne.", "A crystal full of ancient heat.")
    c.sec("Héritage des nains", "Dwarven Legacy")
    c.a("golem", "Le golem ancien", "The Ancient Golem", M.kill("embers:ancient_golem"), "eclat", 1,
        "Les gardiens des ruines naines ne dorment jamais vraiment.", "The guardians of dwarven ruins never truly sleep.")
    c.a("coeur", "Le cœur moteur ancien", "The Ancient Motive Core", "embers:ancient_motive_core", "golem", 1,
        "Le cœur du golem, encore tiède.", "The golem's heart, still warm.")
    c.a("alchimie", "La tablette d'alchimie", "The Alchemy Tablet", ["embers:alchemy_tablet", ("embers:alchemy_pedestal", 4)], "dawnstone", 2,
        "Les aspects des métaux, combinés dans le bon ordre, révèlent des matières oubliées.",
        "Metal aspects, combined in the right order, reveal forgotten materials.")
    c.a("forge_infernale", "La forge infernale", "The Inferno Forge", "embers:inferno_forge", "alchimie", 2,
        "Elle grave des pouvoirs dans tes outils.", "It engraves powers into your tools.")
    c.a("cape", "La cape de cendre", "The Ashen Cloak", "embers:ashen_cloak", "alchimie", 1,
        "Une cape tissée de cendre, chaude et protectrice.", "A cloak woven of ash, warm and protective.", opt=True)
    c.a("baton", "Le bâton de cendre", "The Cinder Staff", "embers:cinder_staff", "alchimie", 1,
        "Il lance des boules de braise.", "It fires balls of ember.", opt=True)
    c.a("rayon", "Le rayon flamboyant", "The Blazing Ray", "embers:blazing_ray", "forge_infernale", 2,
        "Une arme à braise qui tire un rayon brûlant.", "An ember weapon that fires a burning ray.", opt=True)
    c.a("pioche", "La pioche mécanique", "The Clockwork Pickaxe", "embers:clockwork_pickaxe", "forge_infernale", 2,
        "Une pioche qui tourne à la braise.", "A pickaxe that runs on ember.", opt=True)
    c.a("reacteur", "Le réacteur ignem", "The Ignem Reactor", ["embers:ignem_reactor", "embers:catalysis_chamber", "embers:combustion_chamber"], "forge_infernale", 3,
        "Le sommet de la technique naine : une énergie qui ne s'éteint pas.", "The peak of dwarven craft: a power that never goes out.")
    return c


def hexerei(M):
    c = M.chap("hexerei", "lune", "Hexerei", "Hexerei", "hexerei:mixing_cauldron",
               "Sorcellerie des bois : chaudrons, herbes, corbeaux et balais volants.",
               "Woodland witchcraft: cauldrons, herbs, crows and flying brooms.", True)
    c.sec("Les herbes", "Herbs")
    c.a("chaudron", "Le chaudron de mélange", "The Mixing Cauldron", "hexerei:mixing_cauldron", (), 1,
        "Une sorcière sans chaudron, ça n'existe pas.", "A witch without a cauldron doesn't exist.")
    c.a("herbes", "Les herbes de sorcière", "Witch Herbs", [("hexerei:mandrake_root", 4), ("hexerei:belladonna_flowers", 4)], (), 1,
        "Mandragore et belladone poussent dans les marais et les forêts sombres.",
        "Mandrake and belladonna grow in swamps and dark forests.")
    c.a("sechoir", "Le séchoir à herbes", "The Herb Drying Rack", "hexerei:herb_drying_rack", "herbes", 1,
        "Une herbe séchée garde ses pouvoirs plus longtemps.", "A dried herb keeps its powers longer.")
    c.a("sauge", "La sauge séchée", "Dried Sage", ("hexerei:dried_sage", 4), "sechoir", 1,
        "Brûlée, elle chasse les mauvais esprits... et les monstres.", "Burnt, it drives away evil spirits... and monsters.")
    c.a("bocal", "Le bocal à herbes", "The Herb Jar", "hexerei:herb_jar", "sechoir", 1,
        "Pour ranger les herbes comme une vraie herboriste.", "To store herbs like a real herbalist.", opt=True)
    c.a("livre", "Le livre des ombres", "The Book of Shadows", "hexerei:book_of_shadows", "chaudron", 1,
        "Tout le savoir de la sorcellerie.", "All the knowledge of witchcraft.")
    c.a("autel_livre", "L'autel du livre", "The Book of Shadows Altar", "hexerei:book_of_shadows_altar", "livre", 1,
        "Le livre posé sur son autel, ouvert à la bonne page.", "The book set on its altar, open at the right page.", opt=True)
    c.sec("Le balai et les corbeaux", "The Broom and the Crows")
    c.a("balai", "Le balai volant", "The Flying Broom", "hexerei:mahogany_broom", ["chaudron", "herbes"], 3,
        "Sous la pleine lune, un balai qui vole. Que demander de plus ?", "Under the full moon, a broom that flies. What more could you ask?")
    c.a("brosse", "La brosse du balai", "The Broom Brush", "hexerei:broom_brush", "balai", 1,
        "Un balai bien brossé vole plus vite.", "A well-brushed broom flies faster.")
    c.a("embout", "L'embout en netherite", "The Netherite Tip", "hexerei:broom_netherite_tip", "brosse", 1,
        "Pour que ton balai ne s'use jamais.", "So your broom never wears out.", opt=True)
    c.a("corbeau", "Un corbeau familier", "A Crow Familiar", "hexerei:crow_flute", "chaudron", 1,
        "Apprivoise un corbeau : il récolte, il garde, il rapporte.|Les corbeaux se trouvent près des champs ; nourris-les de graines.",
        "Tame a crow: it harvests, guards, fetches.|Crows are found near fields; feed them seeds.")
    c.a("boule", "La boule de cristal", "The Crystal Ball", "hexerei:crystal_ball", "livre", 1,
        "Pour voir ce qui ne se voit pas.", "To see what cannot be seen.", opt=True)
    c.a("bougies", "Les bougies de sorcière", "Witch Candles", ["hexerei:candle_dipper", ("hexerei:candle", 4)], "chaudron", 1,
        "Des bougies trempées dans des herbes, aux effets étranges.", "Candles dipped in herbs, with strange effects.")
    c.a("baguette_sourcier", "La baguette de sourcier", "The Dowsing Rod", "hexerei:dowsing_rod", "herbes", 1,
        "Elle tremble quand un marais est proche.", "It trembles when a swamp is near.", opt=True)
    c.a("druide", "La tenue du druide", "The Druid's Outfit", ["hexerei:witch_helmet", "hexerei:witch_chestplate"], "livre", 1,
        "La tenue de ceux qui parlent aux arbres.", "The outfit of those who speak to trees.", opt=True)
    c.a("sang", "Le sigil de sang", "The Blood Sigil", "hexerei:blood_sigil", "livre", 2,
        "Une magie plus sombre, qui demande un peu de toi.", "A darker magic, that asks a little of you.")
    return c
