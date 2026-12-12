"""Chapitres de l'Equinoxe (communs aux deux voies) des quetes Eternal Craft. Utilise par tools/quetes.py.

c.a(cle, titre fr, titre en, taches, dependances, palier, "ambiance | explication" fr, idem en, ...)
Paliers : 0 lecture, 1 etape, 2 palier, 3 quete cle (hexagone), 4 accomplissement final.
Les cles des quetes de la 0.4.0 ne changent jamais (la progression des joueurs en depend).
Textes ecrits pour Eternal Craft (theme de l'equinoxe) ; l'organisation par mod, les paliers de
recompenses et les quetes cles s'inspirent des grands packs (ATM10, All the Mons) sans en reprendre le texte.
"""


# =================================================================== L'EQUINOXE : LES BASES
def accueil(M):
    """Chapitre d'accueil facon ATM : une grande banniere, puis quelques pages a lire (positions a la main)."""
    c = M.chap("accueil", "equinoxe", "Bienvenue", "Welcome", "minecraft:clock",
               "Le pack en un coup d'œil : les voies, les touches, jouer ensemble.",
               "The pack at a glance: the paths, the keys, playing together.")
    c.manual = True
    D, S, L = M.C.degrade, M.SOL, M.LUNE
    c.a("pack", D("Eternal Craft"), D("Eternal Craft"), M.t_check("J'ai lu", "I've read it"), (), 0, icon="minecraft:clock",
        shape="hexagon", size=2.0, lines=[
            ("&7&oUn monde fait pour durer des années, seul ou avec des amis.", "&7&oA world made to last for years, alone or with friends."), "",
            ("Plus de 370 mods autour d'une idée : l'équinoxe, l'équilibre entre le jour et la nuit. "
             "Le jour, la technologie ; la nuit, la magie. Entre les deux, l'aventure et la vie de tous les jours.",
             "Over 370 mods around one idea: the equinox, the balance between day and night. "
             "By day, technology; by night, magic. In between, adventure and everyday life."), "",
            ("Ce livre compte des dizaines de chapitres. Rien n'est obligatoire et rien ne presse : "
             "commence par &ePremiers pas&r, puis suis tes envies.",
             "This book has dozens of chapters. Nothing is mandatory and there is no rush: "
             "start with &eFirst Steps&r, then follow your wishes."), "",
            ("Un chapitre fini passe en &avert&r dans la liste ; un chapitre commencé est en &bcyan&r.",
             "A finished chapter turns &agreen&r in the list; a started chapter is &bcyan&r.")])
    c.a("voies", "Les voies du livre", "The Paths of the Book", M.t_check("J'ai lu", "I've read it"), (), 0,
        icon="minecraft:compass", lines=[
            ("&7&oTrois couleurs, trois façons de jouer.", "&7&oThree colours, three ways to play."), "",
            (D("L'Équinoxe") + "&r : les bases, la ferme, les autres mondes, les boss, et le grand recueil des collections.",
             D("The Equinox") + "&r: the basics, farming, other worlds, bosses, and the great collection book."),
            (f"{S}La voie du Soleil&r : Create, Mekanism, l'énergie, le stockage AE2, l'automatisation.",
             f"{S}The Path of the Sun&r: Create, Mekanism, power, AE2 storage, automation."),
            (f"{L}La voie de la Lune&r : Ars Nouveau, Botania, Malum, Hexerei, les enchantements.",
             f"{L}The Path of the Moon&r: Ars Nouveau, Botania, Malum, Hexerei, enchanting."), "",
            ("Les deux voies se croisent souvent : une machine a parfois besoin d'un peu de magie.",
             "The two paths cross often: a machine sometimes needs a little magic.")])
    c.a("touches", "Les touches utiles", "Useful Keys", M.t_check("J'ai lu", "I've read it"), (), 0,
        icon="minecraft:tripwire_hook", lines=[
            ("&7&oPersonne ne les retient toutes du premier coup.", "&7&oNobody remembers them all the first time."), "",
            ("&eE&r : inventaire (le bouton du livre de quêtes est en haut à gauche).",
             "&eE&r: inventory (the quest book button is at the top left)."),
            ("&eR&r / &eU&r sur un objet : sa recette / à quoi il sert (JEI).",
             "&eR&r / &eU&r on an item: its recipe / what it is used for (JEI)."),
            ("&eM&r : grande carte. &eU&r : points de passage. &e+&r du pavé numérique : nouveau point de passage.",
             "&eM&r: world map. &eU&r: waypoints. Keypad &e+&r: new waypoint."),
            ("&eB&r : ouvrir le sac à dos porté.", "&eB&r: open the backpack you wear."),
            ("&eV&r : réglages du chat vocal.", "&eV&r: voice chat settings."),
            ("&eAlt&r : menu d'outils de Create.", "&eAlt&r: Create's tool menu."),
            ("&eMaj + clic droit&r, main vide : porter un coffre ou un animal (Carry On).",
             "&eShift + right-click&r, empty hand: carry a chest or an animal (Carry On)."),
            ("&eSuppr&r : jeter l'objet tenu dans la corbeille.", "&eDelete&r: put the held item in the trash slot."),
            ("&e'&r (apostrophe) : menu des groupes et des terres protégées.", "&e'&r (apostrophe): parties and claimed land menu."), "",
            ("Tout se change dans Options > Commandes.", "Everything can be changed in Options > Controls.")])
    c.a("ensemble", "Jouer à plusieurs", "Playing Together", M.t_check("J'ai lu", "I've read it"), (), 0,
        icon="minecraft:cake", lines=[
            ("&7&oUne aventure de plusieurs années se vit mieux à plusieurs.", "&7&oAn adventure of several years is better shared."), "",
            ("Crée ton équipe avec &e/ftbteams party create&r, puis invite avec &e/ftbteams party invite <pseudo>&r : "
             "les quêtes faites par l'un comptent pour toute l'équipe.",
             "Create your team with &e/ftbteams party create&r, then invite with &e/ftbteams party invite <name>&r: "
             "quests done by one count for the whole team."),
            ("Sur la grande carte (&eM&r), clic droit sur les chunks pour protéger ta base.",
             "On the world map (&eM&r), right-click chunks to protect your base."),
            ("Le chat vocal marche par proximité : plus on est près, mieux on s'entend.",
             "Voice chat works by proximity: the closer you are, the better you hear each other.")])
    c.a("lecture", "Comment lire le livre", "How to Read the Book", M.t_check("J'ai lu", "I've read it"), (), 0,
        icon="minecraft:spyglass", lines=[
            ("&7&oSuis la ligne lumineuse, le reste est du bonus.", "&7&oFollow the glowing line, the rest is a bonus."), "",
            ("&6La ligne lumineuse&r : les étapes principales, de gauche à droite, cadre après cadre. Les flèches mènent au cadre suivant.",
             "&6The glowing line&r: the main steps, left to right, frame after frame. Arrows lead to the next frame."),
            ("&6Grand hexagone&r : une étape importante, avec une belle récompense.", "&6Large hexagon&r: an important step, with a great reward."),
            ("&6Petit carré arrondi&r : facultatif.", "&6Small rounded square&r: optional."),
            ("&6Losange « Collection »&r : facultatif, plusieurs objets à réunir dans l'ordre que tu veux.",
             "&6\"Collection\" diamond&r: optional, several items to gather in any order."), "",
            ("Certaines quêtes facultatives restent cachées tant que l'étape d'avant n'est pas faite : le livre se dévoile avec toi.",
             "Some optional quests stay hidden until the step before them is done: the book reveals itself as you go."), "",
            ("Les étapes principales disent quoi faire ensuite, et leur récompense aide souvent à y arriver.",
             "Main steps tell you what to do next, and their reward often helps you get there.")])
    c.a("liens", "Mises à jour et liens", "Updates and Links", M.t_check("J'ai lu", "I've read it"), (), 0,
        icon="minecraft:writable_book", lines=[
            ("&7&oUn monde éternel évolue avec le temps.", "&7&oAn eternal world changes over time."), "",
            ("Le pack se met à jour tout seul au lancement du jeu. Ta progression est gardée d'une version à l'autre.",
             "The pack updates itself when the game starts. Your progress is kept from one version to the next."),
            ("Les nouveautés de chaque version et les anciennes versions sont sur la page du projet :",
             "Each version's changes and older versions are on the project page:"),
            (f"{L}github.com/Kyolomnstr/eternal-craft", f"{L}github.com/Kyolomnstr/eternal-craft"), "",
            ("Change la langue depuis le menu principal plutôt qu'en pleine partie : le jeu recharge tout et peut manquer de mémoire.",
             "Change the language from the main menu rather than in-game: the game reloads everything and may run out of memory.")])
    pos = {"pack": (0.0, 2.75), "voies": (-4.5, 2.75), "touches": (4.5, 2.75), "lecture": (0.0, 5.5), "ensemble": (-4.5, 5.5), "liens": (4.5, 5.5)}
    for q in c.quests:
        for k, (x, y) in pos.items():
            if q["id"] == M.qid("accueil", k):
                q["x"], q["y"] = x, y
    c.images.append({"x": 0.0, "y": -1.5, "width": 16.0, "height": 5.0, "rotation": 0.0,
                     "image": f"{M.NS}:textures/quests/banniere.png"})
    return c


def premiers_pas(M):
    c = M.chap("premiers_pas", "equinoxe", "Premiers pas", "First Steps", "minecraft:oak_sapling",
               "Le début de tout. Deux voies s'ouvriront ensuite.", "Where it all begins. Two paths will open afterwards.")
    D, S, L = M.C.degrade, M.SOL, M.LUNE
    c.sec("Bienvenue", "Welcome")
    c.a("bienvenue", D("Bienvenue dans Eternal Craft"), D("Welcome to Eternal Craft"), M.t_check("C'est parti !", "Let's go!"),
        rewards=[M.r_item("minecraft:bread", 8), M.r_item("minecraft:torch", 16)], icon="minecraft:clock", shape="hexagon", size=2.0,
        lines=[("&7&oLe soleil se lève, la lune n'est jamais loin.", "&7&oThe sun rises, and the moon is never far behind."), "",
               ("Eternal Craft est un monde fait pour durer des années. Ce livre de quêtes te guide sans te presser :",
                "Eternal Craft is a world made to last for years. This quest book guides you without rushing you:"), "",
               (D("L'Équinoxe") + "&r : les bases, les autres mondes, l'aventure, la vie de tous les jours.",
                D("The Equinox") + "&r: the basics, other worlds, adventure and everyday life."),
               (f"{S}Voie du Soleil&r : machines, engrenages et technologie.", f"{S}Path of the Sun&r: machines, gears and technology."),
               (f"{L}Voie de la Lune&r : magie, rituels et mystères.", f"{L}Path of the Moon&r: magic, rituals and mysteries."), "",
               ("Rien n'est obligatoire : suis l'ordre qui te plaît. En équipe, la progression est partagée.",
                "Nothing is mandatory: follow whatever order you like. In a team, progress is shared."), "",
               ("Les quêtes s'affichent dans la langue de ton jeu (Options > Langue).",
                "Quests are shown in your game's language (Options > Language).")])
    c.a("jei", "Le grand livre des recettes", "The Great Recipe Book", M.t_check("Compris", "Got it"), "bienvenue",
        rewards=[M.r_xp(10), M.r_item("minecraft:apple", 8)], icon="minecraft:knowledge_book",
        lines=[("&7&oPersonne ne connaît par cœur les recettes de 370 mods. Même pas les plus vieux sages.",
                "&7&oNobody knows the recipes of 370 mods by heart. Not even the oldest sages."), "",
               ("À droite de ton inventaire, la liste JEI montre tous les objets. Survole un objet et appuie sur &eR&r pour sa recette, "
                "sur &eU&r pour voir à quoi il sert. Tape un nom dans la barre en bas pour chercher.",
                "To the right of your inventory, the JEI list shows every item. Hover an item and press &eR&r for its recipe, "
                "&eU&r to see what it is used for. Type a name in the bar at the bottom to search.")])
    c.a("carte", "Ne jamais se perdre", "Never Get Lost", M.t_check("Compris", "Got it"), "bienvenue",
        rewards=[M.r_item("minecraft:compass"), M.r_xp(10)], icon="minecraft:filled_map",
        dfr="Le monde est grand. Ta mémoire, un peu moins.|La mini-carte est en haut de l'écran. &eM&r ouvre la grande carte, &e+&r du pavé numérique crée un point de passage (maison, mine, base d'un ami), &eU&r les liste. Tes morts y sont marquées aussi.",
        den="The world is big. Your memory, a bit less so.|The minimap sits at the top of the screen. &eM&r opens the world map, keypad &e+&r creates a waypoint (home, mine, a friend's base), &eU&r lists them. Your deaths are marked too.")
    c.a("claims", "Tes terres", "Your Land", M.t_check("Compris", "Got it"), "bienvenue",
        rewards=[M.r_item("minecraft:oak_sign", 4), M.r_xp(10)], icon="minecraft:white_banner",
        dfr="Un coin de monde rien qu'à toi, que personne ne viendra creuser.|Sur la grande carte (&eM&r), clic droit sur les chunks pour les protéger. Les membres de ton groupe peuvent y construire, les autres non.",
        den="A corner of the world all yours, that nobody will dig up.|On the world map (&eM&r), right-click chunks to protect them. Your party members can build there, others cannot.")
    c.a("vocal", "Une voix dans la nuit", "A Voice in the Night", M.t_check("Compris", "Got it"), "bienvenue",
        rewards=[M.r_xp(10), M.r_item("minecraft:note_block", 2)], icon="minecraft:note_block",
        dfr="Parler à quelqu'un au fond d'une mine, c'est quand même plus chaleureux.|Le chat vocal marche par proximité : plus on est près, mieux on s'entend. &eV&r ouvre les réglages (micro, volume, groupes, mode appuyer pour parler ou détection de la voix).",
        den="Talking to someone at the bottom of a mine is much cosier.|Voice chat works by proximity: the closer you are, the better you hear each other. &eV&r opens the settings (microphone, volume, groups, push-to-talk or voice activation).")
    c.a("equipe", "Jouer ensemble", "Playing Together", M.t_check("C'est fait", "Done"), "bienvenue",
        rewards=[M.r_item("minecraft:cake"), M.r_xp(20)], icon="minecraft:cake",
        dfr="Une aventure qui dure des années se vit mieux à plusieurs.|Tape &e/ftbteams party create&r pour créer ton équipe, puis &e/ftbteams party invite <pseudo>&r. Dans une équipe, les quêtes faites par l'un comptent pour tous.",
        den="An adventure that lasts for years is better shared.|Type &e/ftbteams party create&r to create your team, then &e/ftbteams party invite <name>&r. In a team, quests done by one count for everyone.")
    c.a("langue", "Dans ta langue", "In Your Language", M.t_check("Compris", "Got it"), "bienvenue", 0, icon="minecraft:writable_book",
        dfr="Le soleil parle français, la lune parle anglais. Ou l'inverse.|Le livre de quêtes suit la langue du jeu : Options > Langue. Français et anglais sont écrits à la main ; les autres langues affichent l'anglais.",
        den="The sun speaks French, the moon speaks English. Or the other way round.|The quest book follows the game language: Options > Language. French and English are hand-written; other languages show English.")
    c.sec("Survivre", "Survive")
    c.a("bois", "Coupe du bois", "Chop Some Wood", M.t_tag("minecraft:logs", 16, "minecraft:oak_log", "16 bûches (n'importe lesquelles)", "16 logs (any kind)"),
        rewards=[M.r_item("minecraft:apple", 4), M.r_xp(10)],
        dfr="Toute grande aventure commence par un arbre un peu moins grand.|FallingTree abat l'arbre entier d'un coup de hache : accroupis-toi pour ne couper qu'une bûche.",
        den="Every great adventure starts with a slightly smaller tree.|FallingTree fells the whole tree with one axe swing: sneak to cut a single log.")
    c.a("etabli", "Un établi", "A Crafting Table", "minecraft:crafting_table", "bois", rewards=[M.r_item("minecraft:stick", 16)],
        dfr="Quatre planches, une infinité de possibilités.", den="Four planks, endless possibilities.")
    c.a("pierre", "L'âge de pierre", "The Stone Age", ["minecraft:stone_pickaxe", M.t_tag("forge:cobblestone", 32, "minecraft:cobblestone", "32 pierres taillées", "32 cobblestone")],
        "bois", rewards=[M.r_item("minecraft:coal", 8), M.r_xp(15)],
        dfr="Le bois, c'est bien. La pierre, c'est mieux. Le diamant... patience.", den="Wood is good. Stone is better. Diamond... patience.")
    c.a("four", "Un four", "A Furnace", "minecraft:furnace", "pierre", rewards=[M.r_item("minecraft:charcoal", 8)],
        dfr="Fais cuire ta viande : les zombies n'apprécient pas les gens bien nourris.", den="Cook your meat: zombies dislike well-fed people.")
    c.a("lit", "Une bonne nuit", "A Good Night's Sleep", M.t_tag("minecraft:beds", 1, "minecraft:red_bed", "Un lit", "A bed"), "etabli",
        rewards=[M.r_item("minecraft:cooked_beef", 8), M.r_xp(15)],
        dfr="La nuit appartient à la lune. Toi, tu as le droit de dormir.", den="The night belongs to the moon. You are allowed to sleep.")
    c.a("zombie", "Première nuit", "First Night", M.kill("minecraft:zombie", 1, "minecraft:zombie_head"), "lit", opt=True,
        rewards=[M.r_item("minecraft:shield"), M.r_xp(20)],
        dfr="Il grognait, il est tombé. Tu n'es plus tout à fait un débutant.", den="It groaned, it fell. You're not quite a beginner any more.")
    c.a("fer", "Le fer", "Iron", ("minecraft:iron_ingot", 8), "four", rewards=[M.r_item("minecraft:bucket"), M.r_xp(25)],
        dfr="Le métal qui fait tourner le monde. Et bientôt, les engrenages.|VeinMiner : maintiens la touche &e`&r en minant pour casser tout le filon d'un coup.",
        den="The metal that makes the world go round. And soon, the gears.|VeinMiner: hold the &e`&r key while mining to break the whole vein at once.")
    c.a("outils_fer", "Outils de fer", "Iron Tools", ["minecraft:iron_pickaxe", "minecraft:iron_axe"], "fer", rewards=[M.r_item("minecraft:torch", 32)],
        dfr="Une pioche qui ne casse pas au premier caillou.", den="A pickaxe that doesn't break on the first pebble.")
    c.a("armure_fer", "Armure de fer", "Iron Armor", "minecraft:iron_chestplate", "fer", rewards=[M.r_item("minecraft:golden_apple"), M.r_xp(25)],
        dfr="Le monde est vaste et pas toujours aimable. Habille-toi chaudement.", den="The world is vast and not always kind. Dress warmly.")
    c.a("sac", "Un sac à dos", "A Backpack", "sophisticatedbackpacks:backpack", "fer", rewards=[M.r_item("minecraft:leather", 8)],
        dfr="Parce qu'on ramasse toujours plus qu'on ne pensait.", den="Because you always pick up more than you planned.")
    c.a("waystone", "Les pierres de passage", "Waystones", "waystones:waystone", "sac", opt=True,
        rewards=[M.r_item("minecraft:ender_pearl", 2), M.r_xp(30)],
        dfr="Ces vieilles pierres relient les lieux que tu as déjà visités. Pratique pour rentrer dîner.",
        den="These old stones link the places you have already visited. Handy for getting home for dinner.")
    c.a("diamant", "Des diamants !", "Diamonds!", ("minecraft:diamond", 3), ["outils_fer", "armure_fer"], shape="diamond", size=1.5,
        rewards=[M.r_table("butin_equinoxe"), M.r_xp(50)],
        dfr="Ils brillent dans le noir des cavernes, comme de petites étoiles tombées.", den="They shine in the dark of caves, like little fallen stars.")
    c.a("enchantement", "La table d'enchantement", "The Enchanting Table", "minecraft:enchanting_table", "diamant", opt=True,
        rewards=[M.r_item("minecraft:lapis_lazuli", 16), M.r_item("minecraft:experience_bottle", 8)],
        dfr="Un peu de lapis, un peu d'expérience, et tes outils murmurent des mots anciens.|Apotheosis rend les enchantements bien plus profonds : voir le chapitre Enchantements de la Voie de la Lune.",
        den="A little lapis, a little experience, and your tools whisper ancient words.|Apotheosis makes enchanting much deeper: see the Enchanting chapter on the Path of the Moon.")
    c.a("choix", D("Choisis ta voie"), D("Choose Your Path"), M.t_check("Je suis prêt", "I'm ready"), "diamant",
        rewards=[M.r_table("butin_equinoxe"), M.r_table("butin_equinoxe"), M.r_xp(100)], icon="minecraft:compass", shape="hexagon", size=2.0,
        lines=[("&7&oÀ l'équinoxe, le jour et la nuit sont égaux. À toi de pencher d'un côté... ou des deux.",
                "&7&oAt the equinox, day and night are equal. It's up to you to lean one way... or both."), "",
               (f"{S}Voie du Soleil&r : commence par le chapitre {S}Les engrenages&r (Create).",
                f"{S}Path of the Sun&r: start with the {S}Gears&r chapter (Create)."),
               (f"{L}Voie de la Lune&r : commence par {L}Ars Nouveau&r ou {L}Botania&r.",
                f"{L}Path of the Moon&r: start with {L}Ars Nouveau&r or {L}Botania&r."), "",
               ("Rien ne t'empêche de suivre les deux. Les meilleures bases mélangent souvent magie et machines.",
                "Nothing stops you from following both. The best bases often mix magic and machines.")])
    c.a("saisons", "Les saisons", "The Seasons", "sereneseasons:calendar", "four", 1,
        "Le printemps sème, l'été mûrit, l'automne récolte, l'hiver attend.|Serene Seasons : chaque culture ne pousse qu'à certaines saisons (voir l'info-bulle des graines). Le calendrier indique la saison et le jour.",
        "Spring sows, summer ripens, autumn harvests, winter waits.|Serene Seasons: each crop only grows in certain seasons (see the seed tooltip). The calendar shows the season and the day.")
    c.a("faim", "Bien manger", "Eating Well", ("minecraft:cooked_beef", 16), "four", 1,
        "Un ventre vide ne mine pas très loin.|AppleSkin montre dans la barre de faim ce que rapporte chaque aliment, et la saturation qu'il te reste.",
        "An empty stomach doesn't mine very far.|AppleSkin shows on the hunger bar what each food restores, and how much saturation you have left.")
    return c


def stockage(M):
    c = M.chap("stockage", "equinoxe", "Rangement", "Storage", "sophisticatedbackpacks:backpack",
               "Sacs, coffres, tiroirs et étagères : ne plus jamais chercher ses affaires.",
               "Backpacks, chests, drawers and racks: never hunt for your things again.", True)
    c.sec("Les sacs à dos", "Backpacks")
    c.a("sac", "Un sac à dos", "A Backpack", "sophisticatedbackpacks:backpack", (), 1,
        "Le meilleur ami de l'explorateur.|Clic droit en le tenant pour l'ouvrir, ou pose-le au sol (accroupi).",
        "The explorer's best friend.|Right-click while holding it to open it, or place it on the ground (sneaking).")
    c.a("base_amelio", "La base d'amélioration", "The Upgrade Base", "sophisticatedbackpacks:upgrade_base", "sac", 1,
        "Toutes les améliorations commencent ici.", "Every upgrade starts from this.")
    c.a("ramassage", "Ramassage automatique", "Automatic Pickup", "sophisticatedbackpacks:pickup_upgrade", "base_amelio", 1,
        "Les objets filent dans le sac tout seuls.", "Items fly into the bag on their own.")
    c.a("aimant", "L'aimant", "The Magnet", "sophisticatedbackpacks:magnet_upgrade", "ramassage", 1,
        "Plus besoin de courir après les objets.", "No more chasing items around.")
    c.a("refill", "Toujours plein", "Always Stocked", ["sophisticatedbackpacks:refill_upgrade", "sophisticatedbackpacks:restock_upgrade"], "base_amelio", 1,
        "Torches, blocs, nourriture : le sac remplit ta main dès qu'elle se vide.", "Torches, blocks, food: the bag refills your hand as soon as it empties.")
    c.a("outils_sac", "Le changeur d'outils", "The Tool Swapper", "sophisticatedbackpacks:tool_swapper_upgrade", "base_amelio", 1,
        "Pioche, hache, pelle : il choisit le bon outil à ta place.", "Pickaxe, axe, shovel: it picks the right tool for you.")
    c.a("four_sac", "Un four dans le sac", "A Furnace in the Bag", "sophisticatedbackpacks:smelting_upgrade", "base_amelio", 1,
        "Faire cuire ses minerais en marchant. Le luxe.", "Smelting your ores as you walk. Pure luxury.", opt=True)
    c.a("sac_fer", "Un sac en fer", "An Iron Backpack", "sophisticatedbackpacks:iron_backpack", "sac", 1,
        "Plus de place, plus d'emplacements d'amélioration.", "More space, more upgrade slots.")
    c.a("sac_or", "Un sac en or", "A Gold Backpack", "sophisticatedbackpacks:gold_backpack", "sac_fer", 2,
        "Ça brille, et ça contient beaucoup.", "It shines, and it holds a lot.")
    c.a("sac_diamant", "Un sac en diamant", "A Diamond Backpack", "sophisticatedbackpacks:diamond_backpack", "sac_or", 3,
        "Une petite maison sur le dos.", "A little house on your back.")
    c.a("sac_netherite", "Un sac en netherite", "A Netherite Backpack", "sophisticatedbackpacks:netherite_backpack", "sac_diamant", 2,
        "Il ne brûle pas dans la lave. Toi si, attention.", "It doesn't burn in lava. You do, careful.", opt=True)
    c.a("pile", "Des piles plus hautes", "Taller Stacks", "sophisticatedbackpacks:stack_upgrade_tier_1", "sac_fer", 1,
        "Chaque case accepte bien plus qu'une pile normale.", "Each slot holds far more than a normal stack.")
    c.sec("Coffres et tonneaux", "Chests and Barrels")
    c.a("coffre", "Coffres améliorables", "Upgradable Chests", "sophisticatedstorage:chest", (), 1,
        "Un coffre qui grandit avec toi.|Les améliorations de palier le transforment sans rien vider.",
        "A chest that grows with you.|Tier upgrades transform it without emptying it.")
    c.a("coffre_fer", "Un coffre en fer", "An Iron Chest", "sophisticatedstorage:basic_to_iron_tier_upgrade", "coffre", 1,
        "Un clic droit et c'est fait.", "One right-click and it's done.")
    c.a("tonneau", "Le tonneau", "The Barrel", "sophisticatedstorage:barrel", "coffre", 1,
        "Même idée que le coffre, en plus rustique.", "Same idea as the chest, a bit more rustic.")
    c.a("tonneau_limite", "Les tonneaux à compartiments", "Compartment Barrels", "sophisticatedstorage:limited_barrel_4", "tonneau", 1,
        "Quatre objets différents, chacun dans son coin, visibles sur la façade.", "Four different items, each in its corner, visible on the front.")
    c.a("coffre_or", "Un coffre en or", "A Gold Chest", "sophisticatedstorage:iron_to_gold_tier_upgrade", "coffre_fer", 1,
        "Le palier suivant, toujours sans rien vider.", "The next tier, still without emptying anything.")
    c.a("ruban", "Le ruban d'emballage", "Packing Tape", "sophisticatedstorage:packing_tape", "coffre", 1,
        "Emballe un coffre plein et emporte-le sans rien perdre. Idéal pour déménager.", "Wrap a full chest and carry it off without losing anything. Perfect for moving house.")
    c.a("controleur_coffres", "Le contrôleur de stockage", "The Storage Controller", ["sophisticatedstorage:controller", ("sophisticatedstorage:storage_link", 2)], "coffre_or", 2,
        "Tous tes coffres reliés en un seul inventaire.", "All your chests linked into one inventory.")
    c.sec("Tiroirs et étagères", "Drawers and Racks")
    c.a("tiroirs", "Les tiroirs", "Drawers", ("storagedrawers:oak_full_drawers_1", 4), (), 1,
        "Un seul type d'objet par tiroir, mais énormément de place.", "Only one kind of item per drawer, but a huge amount of space.")
    c.a("compacteur", "Le tiroir compacteur", "The Compacting Drawer", "storagedrawers:compacting_drawers_3", "tiroirs", 1,
        "Mets des pépites, récupère des lingots. Et inversement.", "Put in nuggets, get ingots back. And the other way round.")
    c.a("controleur", "Le contrôleur de tiroirs", "The Drawer Controller", "storagedrawers:controller", "tiroirs", 2,
        "Un seul point d'entrée pour tout un mur de tiroirs.", "A single entry point for a whole wall of drawers.")
    c.a("amelio_tiroir", "Des tiroirs plus grands", "Bigger Drawers", "storagedrawers:iron_storage_upgrade", "tiroirs", 1,
        "Une amélioration de stockage multiplie la place de chaque tiroir.", "A storage upgrade multiplies the room in each drawer.")
    c.a("tiroir_diamant", "Des tiroirs immenses", "Huge Drawers", "storagedrawers:diamond_storage_upgrade", "amelio_tiroir", 2,
        "Des milliers de blocs dans une seule façade.", "Thousands of blocks behind a single front.")
    c.a("vide", "Le tiroir à néant", "The Void Drawer", "storagedrawers:void_upgrade", "amelio_tiroir", 1,
        "Le surplus disparaît, le tiroir ne déborde jamais. Parfait pour la pierre.", "The excess vanishes, the drawer never overflows. Perfect for cobblestone.", opt=True)
    c.a("etagere", "Les étagères", "Storage Racks", "storageracks:oak_wood_rack", (), 1,
        "Des étagères où les objets sont posés en vrai, visibles de loin.", "Racks where items really sit on the shelves, visible from afar.")
    c.a("rangement_parfait", "Une base bien rangée", "A Tidy Base", M.t_check("Tout est à sa place", "Everything in its place"),
        ["controleur", "controleur_coffres", "sac_diamant"], 3,
        "Plus jamais « mais où est-ce que j'ai mis ce fichu lingot ? »", "Never again \"where did I put that blasted ingot?\"")
    return c


def qualite_vie(M):
    c = M.chap("qualite_vie", "equinoxe", "Vivre ensemble", "Living Together", "minecraft:campfire",
               "Voyager, dormir, se protéger, jouer à plusieurs : les petits outils qui changent tout.",
               "Travel, sleep, stay safe, play together: the little tools that change everything.", True)
    c.sec("Voyager", "Travel")
    c.a("waystone_trouvee", "Une pierre de passage", "A Waystone", "waystones:waystone", (), 1,
        "On les croise dans les villages et au bord des chemins.|Clic droit pour l'activer : elle s'ajoute à ta liste de destinations.",
        "You find them in villages and along the roads.|Right-click to activate it: it is added to your list of destinations.")
    c.a("parchemin", "Le parchemin de retour", "The Return Scroll", "waystones:return_scroll", "waystone_trouvee", 1,
        "Un parchemin pour rentrer à la dernière pierre activée.", "A scroll to return to the last waystone you activated.")
    c.a("pierre_warp", "La pierre de téléportation", "The Warp Stone", "waystones:warp_stone", "waystone_trouvee", 2,
        "Une pierre de passage dans la poche, réutilisable.", "A waystone in your pocket, reusable.")
    c.a("sharestone", "La pierre partagée", "The Sharestone", "waystones:sharestone", "pierre_warp", 1,
        "Toutes les pierres partagées de la même couleur sont reliées entre elles. Parfait entre amis.",
        "All sharestones of the same colour are linked together. Perfect between friends.")
    c.a("ascenseur", "L'ascenseur", "The Elevator", ("elevatorid:elevator_white", 2), (), 1,
        "Deux blocs l'un au-dessus de l'autre : saute pour monter, accroupis-toi pour descendre.",
        "Two blocks one above the other: jump to go up, sneak to go down.")
    c.sec("Dormir et camper", "Sleep and Camp")
    c.a("sac_couchage", "Le sac de couchage", "The Sleeping Bag", "comforts:sleeping_bag_white", (), 1,
        "Dormir loin de chez soi sans changer son point de réapparition.", "Sleep far from home without moving your respawn point.")
    c.a("hamac", "Le hamac", "The Hammock", "comforts:hammock_white", "sac_couchage", 1,
        "Pour faire la sieste pendant la journée. La lune peut bien attendre.", "For napping during the day. The moon can wait.")
    c.a("feu_camp", "Un feu de camp", "A Campfire", "minecraft:campfire", "sac_couchage", 1,
        "Il cuit, il réchauffe, il éloigne les ombres. Et ses fumées guident les amis perdus.", "It cooks, it warms, it keeps the shadows away. And its smoke guides lost friends.")
    c.sec("Se protéger", "Stay Safe")
    c.a("megatorche", "La Méga Torche", "The Mega Torch", "torchmaster:megatorch", (), 2,
        "Plus aucun monstre n'apparaît naturellement dans un grand rayon autour d'elle.", "No monster spawns naturally within a large radius around it.")
    c.a("lampe_effroi", "La lampe de l'effroi", "The Dread Lamp", "torchmaster:dreadlamp", "megatorche", 1,
        "L'inverse de la Méga Torche : elle empêche les animaux du Nether d'apparaître... ou les attire ailleurs.",
        "The Mega Torch's dark twin: it stops Nether mobs from spawning nearby.", opt=True)
    c.a("lanterne_feral", "La lanterne sauvage", "The Feral Flare Lantern", "torchmaster:feral_flare_lantern", "megatorche", 1,
        "Elle sème de la lumière invisible tout autour d'elle. Adieu les grottes sombres.", "It scatters invisible light all around. Goodbye, dark caves.")
    c.a("totem", "Le totem d'immortalité", "The Totem of Undying", "minecraft:totem_of_undying", (), 2,
        "Une seconde chance, gardée au creux de la main.|Charm of Undying permet de le porter dans un emplacement de bijou.",
        "A second chance, held in your palm.|Charm of Undying lets you wear it in a charm slot.", opt=True)
    c.sec("Jouer à plusieurs", "Play Together")
    c.a("craie", "La craie", "Chalk", "chalk:white_chalk", (), 1,
        "Pour marquer le chemin dans les grottes et retrouver la sortie. Ou laisser des messages aux amis.",
        "To mark the path in caves and find the way out. Or leave messages for friends.")
    c.a("pancarte", "Laisser un mot", "Leave a Note", "minecraft:writable_book", (), 1,
        "Un livre sur un pupitre, à l'entrée de la base : « Je suis à la mine, à ce soir. »",
        "A book on a lectern at the base entrance: \"I'm at the mine, see you tonight.\"")
    c.a("musique", "De la musique pour tous", "Music for Everyone", ["etched:etching_table", "etched:blank_music_disc"], (), 1,
        "Etched grave tes propres disques et les fait jouer dans des boomboxes.", "Etched burns your own records and plays them in boomboxes.", opt=True)
    c.a("boombox", "La boombox", "The Boombox", "etched:boombox", "musique", 1,
        "La musique qui te suit partout. Les voisins vont adorer.", "Music that follows you everywhere. The neighbours will love it.", opt=True)
    c.a("ensemble", "Une vraie communauté", "A Real Community", M.t_check("On est bien ensemble", "We're good together"),
        ["sharestone", "feu_camp", "megatorche", "craie"], 3,
        "Une maison, des amis, des chemins entre les deux. L'équinoxe, c'est l'équilibre.",
        "A home, friends, and paths between them. The equinox is all about balance.")
    return c


def decoration(M):
    c = M.chap("decoration", "equinoxe", "Bâtir et décorer", "Build and Decorate", "supplementaries:flag_white",
               "Supplementaries, Quark, Macaw's, FramedBlocks, meubles et lumières : pour des bases dont on est fier.",
               "Supplementaries, Quark, Macaw's, FramedBlocks, furniture and lights: bases to be proud of.", True)
    c.sec("Les petits plus", "Little Touches")
    c.a("lanterne", "Une lanterne de fer forgé", "A Wrought Iron Sconce", "supplementaries:sconce", (), 1,
        "Une applique murale, pour les couloirs qui ont du caractère.", "A wall sconce, for corridors with character.")
    c.a("enseigne", "Une enseigne", "A Hanging Sign Post", "supplementaries:sign_post_oak", (), 1,
        "Des panneaux directionnels pour ne pas se perdre en ville.", "Directional signposts so nobody gets lost in town.")
    c.a("pot", "Un pot de fleurs", "A Flower Box", "supplementaries:flower_box", (), 1,
        "Une jardinière pour le rebord de la fenêtre.", "A window box for your windowsill.")
    c.a("jarre", "Le bocal", "The Jar", "supplementaries:jar", (), 1,
        "Un bocal en verre : pour des cookies, du miel, ou une luciole.", "A glass jar: for cookies, honey, or a firefly.")
    c.a("drapeau", "Un drapeau", "A Flag", "supplementaries:flag_white", "enseigne", 1,
        "Plante tes couleurs sur ta base. Il flotte au vent.", "Plant your colours on your base. It flutters in the wind.")
    c.a("horloge", "Une horloge", "A Clock Block", "supplementaries:clock_block", "lanterne", 1,
        "Une vraie horloge murale, avec des aiguilles qui tournent.", "A real wall clock, with turning hands.")
    c.sec("Construire autrement", "Build Differently")
    c.a("demi_vertical", "Les dalles verticales", "Vertical Slabs", "quark:oak_vertical_slab", (), 1,
        "Quark ajoute des dalles verticales et bien d'autres formes.", "Quark adds vertical slabs and many other shapes.")
    c.a("pont", "Un pont de Macaw", "A Macaw's Bridge", "mcwbridges:rope_oak_bridge", (), 1,
        "Des ponts tout faits, de la passerelle en corde au pont de pierre.", "Ready-made bridges, from rope walkways to stone bridges.")
    c.a("trappe", "Des trappes de Macaw", "Macaw's Trapdoors", "mcwtrpdoors:oak_barn_trapdoor", "pont", 1,
        "Des dizaines de trappes, de la grange au château.", "Dozens of trapdoors, from barn to castle.")
    c.a("framed", "Les blocs encadrés", "Framed Blocks", "framedblocks:framed_cube", (), 1,
        "Un bloc caméléon : clic droit avec un autre bloc pour prendre son apparence.", "A chameleon block: right-click with another block to take on its look.")
    c.a("framed_marteau", "Le marteau encadré", "The Framed Hammer", "framedblocks:framed_hammer", "framed", 1,
        "Pour retirer le camouflage d'un bloc encadré.", "To remove the camouflage from a framed block.")
    c.a("ciseau", "Le ciseau de Rechiseled", "The Rechiseled Chisel", "rechiseled:chisel", (), 1,
        "Des centaines de variantes pour la pierre, le bois et les métaux.", "Hundreds of variants for stone, wood and metals.")
    c.a("brindilles", "Twigs", "Twigs", "twigs:twig", (), 1,
        "Brindilles, cailloux, tables rustiques : les détails qui rendent un lieu vivant.", "Twigs, pebbles, rustic tables: the details that bring a place to life.")
    c.a("argile", "L'argile cuite", "Clayworks", "clayworks:terracotta_bricks", (), 1,
        "Des briques et des tuiles en terre cuite pour les toits du sud.", "Terracotta bricks and tiles for southern rooftops.", opt=True)
    c.sec("Meubles et lumières", "Furniture and Lights")
    c.a("meuble", "Un meuble de Valhelsia", "A Valhelsia Furniture Piece", "valhelsia_furniture:oak_table", (), 1,
        "Tables, chaises, armoires : une maison qui a l'air habitée.", "Tables, chairs, wardrobes: a home that looks lived in.")
    c.a("refurbished", "La cuisine équipée", "The Fitted Kitchen", "refurbished_furniture:oak_kitchen_sink", "meuble", 1,
        "MrCrayfish's Furniture Refurbished : évier, frigo, cuisinière qui marchent vraiment.", "MrCrayfish's Furniture Refurbished: sink, fridge and stove that actually work.")
    c.a("guirlande", "Des guirlandes lumineuses", "Fairy Lights", ["fairylights:hanging_lights", "fairylights:fairy_light"], (), 1,
        "Tends une guirlande entre deux poteaux. Les soirs de fête n'ont jamais été aussi beaux.",
        "String lights between two posts. Festive evenings have never looked so good.")
    c.a("lanterne_papier", "Une lanterne en papier", "A Paper Lantern", "fairylights:paper_lantern", "guirlande", 1,
        "Pour les jardins japonais et les nuits de pleine lune.", "For Japanese gardens and full-moon nights.")
    c.a("chevalet", "Le chevalet", "The Easel", ["xercapaint:item_easel", "xercapaint:item_palette", "xercapaint:item_canvas"], (), 1,
        "Joy of Painting : peins de vrais tableaux, pixel par pixel.", "Joy of Painting: paint real pictures, pixel by pixel.")
    c.a("peluche", "Une peluche", "A Plushie", "plushie_buddies:plushie_creeper", (), 1,
        "Même les aventuriers ont besoin d'un câlin.", "Even adventurers need a hug.", opt=True)
    c.a("belle_base", "Une base dont on est fier", "A Base to Be Proud Of", M.t_check("Elle est magnifique", "It's beautiful"),
        ["drapeau", "framed", "refurbished", "guirlande", "ciseau"], 3,
        "Le soleil s'y lève sur des toits soignés, la lune s'y couche sur des lanternes allumées.",
        "The sun rises over neat rooftops, the moon sets over glowing lanterns.")
    return c


# =================================================================== L'EQUINOXE : TERRE ET TABLE
def ferme_cuisine(M):
    c = M.chap("ferme_cuisine", "equinoxe_terre", "Ferme et cuisine", "Farm and Kitchen", "farmersdelight:cooking_pot",
               "Cultiver, cuisiner, bien manger : Farmer's Delight et les mods Let's Do.",
               "Grow, cook, eat well: Farmer's Delight and the Let's Do mods.", True)
    c.sec("Farmer's Delight", "Farmer's Delight")
    c.a("couteau", "Un couteau de cuisine", "A Kitchen Knife", "farmersdelight:flint_knife", (), 1,
        "Toute bonne cuisine commence par un bon couteau. Même en silex.|Le couteau récolte la paille sur les herbes hautes et découpe les aliments.",
        "All good cooking starts with a good knife. Even a flint one.|The knife harvests straw from tall grass and cuts up food.")
    c.a("potager", "Le potager", "The Vegetable Patch", [("farmersdelight:tomato", 8), ("farmersdelight:cabbage", 8), ("farmersdelight:onion", 8), ("farmersdelight:rice", 8)],
        "couteau", 1, "Les graines sauvages poussent dans l'herbe des plaines et près de l'eau. Il suffit de regarder par terre.",
        "Wild seeds grow in the grass of the plains and near water. Just look down.")
    c.a("planche", "La planche à découper", "The Cutting Board", "farmersdelight:cutting_board", "couteau", 1,
        "Pose un aliment dessus, frappe avec le couteau. Simple, efficace.", "Put food on it, strike with the knife. Simple and effective.")
    c.a("marmite", "La marmite", "The Cooking Pot", "farmersdelight:cooking_pot", "couteau", 1,
        "Un feu dessous, des ingrédients dedans, et la magie opère.|Place la marmite sur un feu de camp ou une cuisinière.",
        "A fire below, ingredients inside, and the magic happens.|Put the pot on a campfire or a stove.")
    c.a("poele", "Poêle et cuisinière", "Skillet and Stove", ["farmersdelight:skillet", "farmersdelight:stove"], "marmite", 1,
        "Une cuisinière ne s'éteint jamais. Pratique pour les grandes tablées.", "A stove never goes out. Handy for big tables.")
    c.a("compost", "Une terre riche", "Rich Soil", ["farmersdelight:organic_compost", ("farmersdelight:rich_soil", 4)], "potager", 2,
        "Le compost se transforme tout seul en terre riche. Les cultures y poussent plus vite, les champignons y deviennent géants.",
        "Compost turns into rich soil on its own. Crops grow faster on it, and mushrooms grow huge.")
    c.a("ragout", "Un ragoût réconfortant", "A Comforting Stew", "farmersdelight:beef_stew", ["marmite", "potager"], 1,
        "Rien de tel après une longue nuit à miner.", "Nothing beats it after a long night of mining.")
    c.a("tarte", "Une tarte maison", "A Homemade Pie", "farmersdelight:apple_pie", "planche", 1,
        "Pose-la sur la table : chacun prend sa part.", "Put it on the table: everyone takes a slice.")
    c.a("sandwich", "Un sandwich de voyage", "A Travel Sandwich", "farmersdelight:mutton_wrap", "planche", 1,
        "Facile à emporter au fond d'une mine.", "Easy to carry down a mine.")
    c.a("canard_chien", "Un os pour le chien", "A Bone for the Dog", "farmersdelight:dog_food", "marmite", 1,
        "Les loups apprivoisés aussi méritent un bon repas. Ils guérissent et deviennent plus forts.",
        "Tamed wolves deserve a good meal too. They heal and grow stronger.", opt=True)
    c.a("festin", "Un festin pour l'équipe", "A Feast for the Team", ["farmersdelight:roast_chicken_block", "farmersdelight:shepherds_pie_block",
                                                                     "farmersdelight:honey_glazed_ham_block"], ["ragout", "poele"], 3,
        "Le jour et la nuit sont égaux, et la table est pleine. C'est ça, l'équinoxe.|Ces plats se posent au sol et se partagent à plusieurs.",
        "Day and night are equal, and the table is full. That's the equinox.|These dishes are placed on the ground and shared.")
    c.sec("Cuisines du monde", "World Cuisines")
    c.a("nether_delight", "La cuisine du Nether", "Nether Cuisine", "nethersdelight:blackstone_stove", "marmite", 1,
        "Nether's Delight : cuisiner les hoglins et les champignons du Nether. Sur une cuisinière en roche noire.",
        "Nether's Delight: cook hoglins and Nether fungi. On a blackstone stove.")
    c.a("ocean_delight", "Les saveurs de l'océan", "Flavours of the Sea", "oceansdelight:guardian_soup", "marmite", 1,
        "Ocean's Delight : même les gardiens ont bon goût, paraît-il.", "Ocean's Delight: even guardians taste good, apparently.", opt=True)
    c.a("crepuscule_delight", "Les saveurs du Crépuscule", "Twilight Flavours", "twilightdelight:borer_tear_soup", "marmite", 1,
        "Twilight's Flavors : les ingrédients de la Forêt du Crépuscule passent en cuisine.",
        "Twilight's Flavors: ingredients from the Twilight Forest go into the kitchen.", opt=True)
    c.a("napolitain", "Une glace napolitaine", "Neapolitan Ice Cream", "neapolitan:neapolitan_ice_cream", "potager", 1,
        "Chocolat, vanille, fraise : les trois en une seule coupe.", "Chocolate, vanilla, strawberry: all three in one bowl.")
    c.a("baies", "Des baies à profusion", "Berries Galore", ("minecraft:sweet_berries", 16), "potager", 1,
        "Berry Good : les buissons de baies ne piquent plus quand on marche avec précaution.",
        "Berry Good: berry bushes no longer prick you when you walk carefully.")
    c.sec("Les vignes et le pain", "Vines and Bread")
    c.a("vigne", "La vigne", "The Vineyard", [("vinery:red_grape", 16), ("vinery:white_grape", 16)], "potager", 1,
        "Les raisins sauvages se cachent dans les plaines et les jungles. La patience fait le reste.",
        "Wild grapes hide in plains and jungles. Patience does the rest.")
    c.a("pressoir", "Le pressoir", "The Press", "vinery:apple_press", "vigne", 1, "Écraser des raisins, c'est un art. Ou un sport.",
        "Crushing grapes is an art. Or a sport.")
    c.a("tonneau", "Le tonneau de fermentation", "The Fermentation Barrel", "vinery:fermentation_barrel", "pressoir", 1,
        "Le temps fait son œuvre dans le noir et le silence.", "Time does its work in darkness and silence.")
    c.a("vin", "Un grand cru", "A Fine Vintage", "vinery:red_wine", "tonneau", 2, "À boire avec modération, même pour un aventurier.",
        "To be enjoyed in moderation, even by an adventurer.")
    c.a("boulanger", "Le plan du boulanger", "The Baker's Counter", "bakery:baker_station", "planche", 1, "Farine, eau, et un peu d'amour.",
        "Flour, water, and a little love.")
    c.a("baguette", "Une baguette bien croustillante", "A Crusty Baguette", ("bakery:baguette", 4), "boulanger", 1, "Indispensable.", "Essential.")
    c.a("gateau", "Un gâteau de fête", "A Party Cake", "bakery:chocolate_cake", "boulanger", 1,
        "Pour un anniversaire, ou pour fêter la première étoile du Nether.", "For a birthday, or to celebrate your first Nether star.")
    c.a("houblon", "Le houblon", "Hops", ("brewery:hops", 16), "potager", 1, "Une plante grimpante au parfum amer.", "A climbing plant with a bitter scent.")
    c.a("brasserie", "La brasserie", "The Brewery", ["brewery:wooden_brewingstation", "brewery:beer_mug"], "houblon", 2,
        "Une chope bien fraîche après une journée de construction.", "A nice cold mug after a day of building.")
    c.a("tisane", "Une tisane", "A Herbal Tea", "herbalbrews:green_tea", "potager", 1,
        "HerbalBrews : thés et tisanes, pour se réchauffer pendant l'hiver.", "HerbalBrews: teas and infusions to warm up in winter.")
    c.a("fromage", "Le fromage de montagne", "Mountain Cheese", "meadow:cheese_form", "potager", 1,
        "Meadow : des prairies, des chèvres et du fromage.", "Meadow: meadows, goats and cheese.", opt=True)
    c.a("bougie_diner", "Un dîner aux chandelles", "A Candlelit Dinner", "candlelight:cooking_pan", "poele", 1,
        "Candlelight : de la belle vaisselle et des plats élégants.", "Candlelight: fine tableware and elegant dishes.", opt=True)
    c.sec("La ferme", "The Farm")
    c.a("ferme", "Épouvantail et arroseur", "Scarecrow and Sprinkler", ["farm_and_charm:scarecrow", "farm_and_charm:water_sprinkler"], "compost", 1,
        "Les corbeaux n'ont qu'à bien se tenir.", "The crows had better behave.")
    c.a("mangeoire", "La mangeoire", "The Feeding Trough", "farm_and_charm:feeding_trough", "ferme", 1,
        "Des animaux bien nourris se reproduisent tout seuls.", "Well-fed animals breed on their own.")
    c.a("moulin_farine", "Le moulin à farine", "The Flour Mill", "farm_and_charm:mincer", "ferme", 1,
        "Farm and Charm moud le grain et hache la viande.", "Farm and Charm grinds grain and minces meat.")
    c.a("recolte_clic", "Récolter d'un clic", "Harvest with a Click", ("minecraft:wheat", 64), "potager", 1,
        "Right Click Harvest : clic droit sur une culture mûre pour la récolter et la replanter d'un coup.",
        "Right Click Harvest: right-click a ripe crop to harvest and replant it in one go.")
    c.a("grand_chef", "Un grand chef", "A Great Chef", M.t_check("Mes amis se régalent", "My friends are feasting"),
        ["festin", "vin", "brasserie", "gateau", "mangeoire"], 4,
        "Une table pleine, des amis autour, la lune dans la fenêtre. Que demander de plus ?",
        "A full table, friends around it, the moon in the window. What more could you want?")
    return c


from quetes_eq_terre import abeilles, colonies, elevage, peche  # noqa: E402
from quetes_eq_mondes import (aether, alexscaves, bumblezone, crepuscule, exploration, fin, nether,  # noqa: E402
                              profondeurs, undergarden)
from quetes_eq_aventure import armes, bestiaire, boss, equipement, eternite  # noqa: E402

from quetes_eq_mondes_plus import _biomes, _bumblezone, _eternite, _fin, _nether, _profondeurs, _undergarden  # noqa: E402
from quetes_so_plus import _armes  # noqa: E402
from quetes_eq_recueil import CHAPITRES as RECUEIL  # noqa: E402
from quetes_bestiaire import CHAPITRES as BESTIAIRE  # noqa: E402
from quetes_eq_complements import biomes, plus, _bestiaire, _deco, _ferme, _qualite  # noqa: E402
import quetes_audit as Q  # noqa: E402

CHAPITRES = [accueil, premiers_pas, plus(stockage, Q._stockage), plus(plus(qualite_vie, _qualite), Q._qualite2), plus(decoration, _deco), plus(ferme_cuisine, _ferme),
             abeilles, peche, plus(elevage, Q._elevage), plus(colonies, Q._colonies),
             exploration, plus(biomes, _biomes), plus(plus(nether, _nether), Q._nether3), plus(crepuscule, Q._crepuscule),
             plus(aether, Q._aether), plus(plus(undergarden, _undergarden), Q._undergarden2),
             plus(bumblezone, _bumblezone), plus(alexscaves, Q._alexscaves), plus(profondeurs, _profondeurs), plus(plus(fin, _fin), Q._fin2),
             plus(bestiaire, _bestiaire), plus(boss, Q._boss), Q.alexsmobs, Q.reliques, plus(equipement, Q._equipement), plus(armes, _armes), plus(eternite, _eternite)] + BESTIAIRE + RECUEIL + [Q.delices]
