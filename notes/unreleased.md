### Le livre de quêtes s'agrandit

Le livre passe de **22 chapitres et 288 quêtes** à **46 chapitres et 1252 quêtes**. Chaque mod important a
maintenant un vrai chapitre, avec une progression en arbre, des sections numérotées et des quêtes de lecture
(carrées) qui expliquent ce qui n'est pas évident.

- **L'Équinoxe** est rangée en quatre groupes : les bases, la terre et la table, les autres mondes, l'aventure
  et le combat. Nouveaux chapitres : qualité de vie, décoration, abeilles et vergers, pêche, élevage, le Nether,
  la Forêt du Crépuscule, l'Aether, l'Undergarden, la Bumblezone, Alex's Caves, les profondeurs, l'End, les
  biomes du monde, le bestiaire, l'équipement et les armes à feu (TaCZ).
- **La Voie du Soleil** est rangée en trois groupes : Create, l'industrie, l'énergie et les réseaux. Nouveaux
  chapitres : Create : extensions (Big Cannons, Radar, Ender Transmission, Enchantment Industry, blocs
  imitateurs), Integrated Dynamics et Ordinateurs (ComputerCraft, Advanced Peripherals). Mekanism, Immersive
  Engineering, PneumaticCraft, Ad Astra, Powah, Extreme Reactors, Flux Networks et AE2 (avec ses extensions)
  sont beaucoup plus détaillés.
- **La Voie de la Lune** est rangée en deux groupes : les arcanes et les mystères. Nouveaux chapitres :
  Terramity (gemmes, bijoux, armes, gnomes, fées, monstres légendaires), Enchantements (Apotheosis) et Péchés
  et jardins des morts. Ars Nouveau, Botania, Malum, Forbidden et Arcanus, Embers et Hexerei sont beaucoup plus
  détaillés.
- **Ta progression est conservée** : toutes les anciennes quêtes gardent leur identifiant, ce qui a déjà été
  fait reste fait, et les récompenses déjà prises ne reviennent pas.
- Le titre du chapitre Forbidden et Arcanus affichait « Invalid formatting! » : c'est corrigé, et le générateur
  de quêtes vérifie maintenant chaque texte.

### Le livre en français et en anglais

Le livre de quêtes (chapitres, quêtes, descriptions, groupes, coffres de récompense) existe maintenant en
**français et en anglais**. Il suit la langue du jeu : **Options → Langue**. Le français s'affiche en
français ; toutes les autres langues affichent l'anglais.

### Carte de Xaero : aussi installée sur le serveur

Xaero's Minimap et Xaero's World Map sont maintenant installés **sur le serveur aussi**. Le serveur donne à la
carte un identifiant de monde fiable, ce qui évite les cartes qui se mélangent ou repartent de zéro (par
exemple quand l'adresse du serveur change).

- **Choisir la carte du serveur** : ouvre la carte (touche **M**). Si la carte te demande quel monde utiliser,
  choisis **« Server »** (la carte fournie par le serveur) et confirme.
- **Retrouver ton ancienne carte** si elle n'apparaît pas : quitte le jeu, puis dans le dossier de l'instance
  (Prism → clic droit sur Eternal Craft → Dossier → `minecraft`), ouvre `xaero/world-map/`.
  - Ton ancienne carte est dans `Multiplayer_<adresse du serveur>`. Dedans : `null` = le monde normal,
    `DIM-1` = le Nether, `DIM1` = l'End, et dans chacun un dossier `mw$default` (ou `mw...`) qui contient la carte.
  - Le dossier de la nouvelle carte (celle du serveur) a été créé à côté, avec la même organisation.
    Copie le contenu de l'ancien `mw$default` dans le dossier de la nouvelle carte (même dimension), puis
    relance le jeu.
  - Si l'**adresse du serveur change**, renomme simplement le dossier `Multiplayer_<ancienne adresse>` en
    `Multiplayer_<nouvelle adresse>` (dans `xaero/world-map/` et dans `xaero/minimap/` pour les points de
    passage).
- Fais une copie du dossier `xaero` avant de toucher à quoi que ce soit.

### Rectangle noir dans les inventaires

Dans l'inventaire et dans les terminaux AE2, la tête du personnage était cachée par un rectangle noir
(avec ou sans arme en main). La cause : **Figura** remplaçait l'aperçu du joueur par son propre rendu.
Cette option est maintenant désactivée (`config/figura.json` : `figura_inventory` = false) : l'aperçu
redevient celui de Minecraft. Le reste de Figura (avatars) ne change pas. Pour la remettre :
Figura → Paramètres → « Figura Inventory ».

### Plantage aléatoire au démarrage (MEGA Cells)

Le jeu ou le serveur pouvait s'arrêter au démarrage avec « Mod Loading has failed » à cause de
**MEGA Cells** et **AE2 MEGA Things**, qui se chargeaient parfois dans le mauvais ordre (environ un
lancement sur trois lors des tests). Forge charge maintenant les mods un par un, dans l'ordre demandé
(`config/fml.toml` : `maxThreads = 1`). Le démarrage prend environ 20 secondes de plus, mais ne plante plus.
