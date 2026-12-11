"""Le grand bestiaire : une quete par creature du pack, rangee par monde. Utilise par tools/quetes.py.

Facon « tableau de primes » d'ATM10 : les monstres courants ont trois rangs (I, II, III), les autres une seule
chasse ; les betes paisibles se contentent d'etre observees de pres. Chaque creature donne quelque chose d'utile,
chaque section se termine par un prix au choix et un sac de butin.

Une ligne par creature :  id mode [nom francais] [: phrase fr / phrase en]
  mode  r   monstre courant, trois rangs        kN  en vaincre N        b  boss (1)        o  a observer
Le nom francais n'est ecrit que si le mod n'en fournit pas (sinon le jeu affiche le sien).
Les noms du jeu, le butin, la vie et les biomes viennent de tools/bestiaire_donnees.json (extrait des mods et du
registre par le serveur de test).
"""
from __future__ import annotations

import json
from pathlib import Path

DONNEES = json.loads((Path(__file__).resolve().parent / "bestiaire_donnees.json").read_text(encoding="utf-8"))

# (cle, titre fr, titre en, icone, sous-titre fr, sous-titre en, [(cle section, fr, en, mod, lignes)])
LIVRE = [
    ("best_nuit", "Les monstres de la nuit", "Monsters of the Night", "minecraft:zombie_head",
     "Les rencontres de tous les soirs, et leurs cousins des biomes lointains.",
     "Every evening's encounters, and their cousins from faraway biomes.", [
        ("classiques", "Les classiques", "The Classics", "minecraft", """
zombie r : Lent, mais jamais seul. / Slow, but never alone.
skeleton r : Cours en zigzag, ou mets un arbre entre vous. / Zigzag, or put a tree between you.
creeper r : Un pas en arrière au premier sifflement. / Step back at the first hiss.
spider r : Paisible en plein jour, grimpeuse la nuit. / Calm in daylight, a climber at night.
enderman r : Regarde ses pieds, jamais ses yeux. / Look at its feet, never its eyes.
witch r : Elle se soigne : frappe vite et de près. / She heals herself: strike fast and close.
phantom r : Dors, et il t'oublie. / Sleep, and it forgets you.
slime r : Une grosse boule en cache beaucoup de petites. / One big blob hides many small ones.
husk k5 : Le zombie du désert donne faim et ne brûle pas. / The desert zombie makes you hungry and never burns.
stray k5 : Ses flèches ralentissent. / Its arrows slow you down.
cave_spider k5 : Dans les mines abandonnées. Prends du lait contre son poison. / In abandoned mines. Bring milk for its poison.
zombie_villager k5 : Une pomme dorée et une potion de faiblesse peuvent le guérir. / A golden apple and a weakness potion can cure it.
drowned k5 : Certains tiennent un trident. / Some of them hold a trident.
silverfish k5
warden b : Le gardien aveugle des profondeurs. Le plus sage est encore de le laisser dormir. / The blind keeper of the deep. The wisest move is to let it sleep.
"""),
        ("creepers", "Les creepers des biomes", "Biome Creepers", "creeperoverhaul", """
badlands_creeper k3 Creeper des badlands
bamboo_creeper k3 Creeper des bambous
beach_creeper k3 Creeper des plages
cave_creeper k3 Creeper des cavernes
dark_oak_creeper k3 Creeper des forêts noires
desert_creeper k3 Creeper du désert
dripstone_creeper k3 Creeper des stalactites
hills_creeper k3 Creeper des collines
jungle_creeper k3 Creeper de la jungle
mushroom_creeper k3 Creeper champignon
ocean_creeper k3 Creeper des océans
savannah_creeper k3 Creeper de la savane
snowy_creeper k3 Creeper des neiges
spruce_creeper k3 Creeper des sapins
swamp_creeper k3 Creeper des marais
"""),
        ("endermen", "Les endermen des biomes", "Biome Endermen", "endermanoverhaul", """
badlands_enderman k2 Enderman des badlands
cave_enderman k2 Enderman des cavernes
coral_enderman k2 Enderman des coraux
crimson_forest_enderman k2 Enderman carmin
dark_oak_enderman k2 Enderman des forêts noires
desert_enderman k2 Enderman du désert
end_enderman k2 Enderman de l'End
end_islands_enderman k2 Enderman des îles de l'End
flower_fields_enderman k2 Enderman des champs de fleurs
ice_spikes_enderman k2 Enderman des pics de glace
mushroom_fields_enderman k2 Enderman champignon
nether_wastes_enderman k2 Enderman du Nether
savanna_enderman k2 Enderman de la savane
snowy_enderman k2 Enderman des neiges
soulsand_valley_enderman k2 Enderman des âmes
swamp_enderman k2 Enderman des marais
warped_forest_enderman k2 Enderman biscornu
windswept_hills_enderman k2 Enderman des collines venteuses
"""),
        ("petits", "Petits, mais méchants", "Small but Mean", "mekanismadditions", """
baby_creeper k3 : Un creeper de poche. La même explosion, en plus rapide. / A pocket creeper. Same bang, only faster.
baby_enderman k3
baby_skeleton k3
baby_stray k3
baby_wither_skeleton k3
"""),
     ]),
    ("best_animaux", "Les animaux des terres", "Animals of the Land", "minecraft:wheat",
     "Les bêtes paisibles s'observent : approche-toi à trois pas et regarde-les, sans les blesser.",
     "Peaceful animals are for watching: come within three steps and look at them, without harming them.", [
        ("ferme", "La ferme", "The Farm", "minecraft", """
cow o
sheep o
pig o
chicken o
horse o
donkey o
mule o
llama o : Une caravane de lamas porte beaucoup de bagages. / A llama caravan carries a lot of luggage.
goat o : Ne lui tourne pas le dos au bord d'une falaise. / Never turn your back on it near a cliff.
rabbit o
cat o : Les creepers en ont une peur bleue. / Creepers are terrified of them.
wolf o : Quelques os, et tu as un ami pour la vie. / A few bones, and you have a friend for life.
bee o : Ne touche pas à la ruche sans feu de camp en dessous. / Don't touch the hive without a campfire below.
iron_golem o
snow_golem o
villager o
wandering_trader o
trader_llama o
skeleton_horse o : Il naît d'un piège, un soir d'orage. / Born of a trap, on a stormy night.
"""),
        ("sauvages", "Les bêtes sauvages", "Wild Beasts", "minecraft", """
fox o
ocelot o
parrot o
panda o
polar_bear o : Jolie de loin. De très loin si elle a un petit. / Lovely from afar. Very far if it has a cub.
bat o
camel o : Deux personnes peuvent monter dessus. / Two people can ride it.
frog o
mooshroom o
sniffer o : Il retrouve des graines oubliées depuis des siècles. / It digs up seeds forgotten for centuries.
allay o : Donne-lui un objet, il t'en rapporte d'autres. / Hand it an item and it brings you more.
axolotl o
turtle o
"""),
        ("compagnons", "Les petits compagnons", "Little Companions", "crittersandcompanions", """
otter o
red_panda o
ferret o
shima_enaga o
dragonfly o
jumping_spider o
ladybug o Coccinelle
leaf_insect o
roly_poly o Cloporte
snail o Escargot
stag_beetle o Lucane
stick_bug o Phasme
weevil o Charançon
"""),
        ("paturages", "Les pâturages et les bois", "Pastures and Woods", "*", """
meadow:wooly_sheep o Mouton laineux
meadow:wooly_cow o Vache laineuse
meadow:water_buffalo o Buffle d'eau
buzzier_bees:grizzly_bear o Grizzly
buzzier_bees:moobloom o Mooflor
autumnity:snail o
autumnity:turkey o
ecologics:squirrel o
ecologics:penguin o
quark:shiba o
quark:crab o
quark:stoneling o
quark:foxhound o
neapolitan:chimpanzee o Chimpanzé
neapolitan:plantain_spider k3 Araignée plantain
sullysmod:tortoise o Tortue terrestre
atmospheric:cochineal o Cochenille
pridemoths:moth o Papillon de nuit
hexerei:crow o Corbeau
hexerei:owl o Hibou
vinery:wandering_winemaker o
"""),
        ("butineuses", "Les abeilles sauvages", "Wild Bees", "productivebees", """
ashy_mining_bee o Abeille mineuse cendrée
blue_banded_bee o Abeille à bandes bleues
bumble_bee o Bourdon
chocolate_mining_bee o Abeille mineuse chocolat
collector_bee o Abeille collectionneuse
creeper_bee o Creepabeille
cupid_bee o Abeille cupidon
digger_bee o Abeille fouisseuse
dye_bee o Abeille teinturière
farmer_bee o Abeille fermière
green_carpenter_bee o Abeille charpentière verte
hoarder_bee o Abeille amasseuse
leafcutter_bee o Abeille coupeuse de feuilles
lumber_bee o Abeille bûcheronne
mason_bee o Abeille maçonne
neon_cuckoo_bee o Abeille coucou néon
nomad_bee o Abeille nomade
quarry_bee o Abeille carrière
rancher_bee o Abeille éleveuse
reed_bee o Abeille des roseaux
resin_bee o Abeille à résine
sweat_bee o Abeille de la sueur
yellow_black_carpenter_bee o Abeille charpentière jaune
"""),
     ]),
    ("best_alex", "Les créatures d'Alex", "Alex's Creatures", "alexsmobs:animal_dictionary",
     "Alex's Mobs, région par région. Le dictionnaire des animaux les décrit toutes.",
     "Alex's Mobs, region by region. The animal dictionary describes them all.", [
        ("forets", "Forêts et montagnes", "Forests and Mountains", "alexsmobs", """
grizzly_bear o : Offre-lui du miel avant de t'approcher. / Offer it honey before you get close.
raccoon o : Il lave ce qu'il vole. / It washes what it steals.
moose o
blue_jay o
crow o : Il picore tes cultures, sauf si tu l'apprivoises. / It pecks at your crops, unless you tame it.
bald_eagle o : Avec un gant de fauconnier, il chasse pour toi. / With a falconry glove, it hunts for you.
skunk o
snow_leopard o
sugar_glider o
potoo o
banana_slug o
leafcutter_ant o
fly o
cockroach o
hummingbird o
sunbird o
"""),
        ("savanes", "Savanes et déserts", "Savannas and Deserts", "alexsmobs", """
elephant o
gazelle o
rhinoceros o
roadrunner o
jerboa o
emu o
kangaroo o
maned_wolf o
gelada_monkey o
bison o
rattlesnake k3 : S'il sonne, recule. / If it rattles, back off.
guster k3
tusklin k2
"""),
        ("jungles", "Jungles et marais", "Jungles and Swamps", "alexsmobs", """
gorilla o
capuchin_monkey o
tiger o
toucan o
anaconda k1
anteater o
komodo_dragon k1
shoebill o
crocodile k2 : On le prend souvent pour un tronc. / Often mistaken for a log.
caiman o
alligator_snapping_turtle o
rain_frog o
terrapin o
platypus o
mudskipper o
warped_toad o
dropbear k2
tarantula_hawk k2
tasmanian_devil o
crimson_mosquito k5 : Elle gonfle à chaque goutte qu'elle boit. / It swells with every drop it drinks.
"""),
        ("mers", "Mers et rivages", "Seas and Shores", "alexsmobs", """
seal o
orca o
seagull o : Garde ton pain près de toi. / Keep your bread close.
hammerhead_shark k1
cachalot_whale o : Échouée sur une plage, elle a besoin d'aide. / Stranded on a beach, it needs help.
giant_squid k1
lobster o
mantis_shrimp o
mimic_octopus o
blobfish o
frilled_shark k2
comb_jelly o
flying_fish o
catfish o
devils_hole_pupfish o
triops o
skelewag k2
"""),
        ("mondes", "Nether, End et autres frayeurs", "Nether, End and Other Frights", "alexsmobs", """
bone_serpent k1 : Il nage dans la lave comme un poisson dans l'eau. / It swims in lava like a fish in water.
straddler k3
laviathan o : Une monture pour traverser les mers de lave. / A mount for crossing seas of lava.
soul_vulture k3
warped_mosco b : Une mouche qui a bu trop de sang biscornu. / A fly that drank too much warped blood.
endergrade o
enderiophage k2
cosmaw o : Apprivoisé, il te rattrape si tu tombes dans le vide. / Once tamed, it catches you if you fall into the void.
cosmic_cod o
mimicube k3
spectre o
mungus o
bunfungus o
rocky_roller k2
flutter o
froststalker k3
skreecher k2
underminer k1
murmur k1
farseer b : Il te voit bien avant que tu ne le voies. / It sees you long before you see it.
void_worm b : Il tourne sous les îles de l'End. / It circles beneath the End islands.
centipede_head k2 : Tranche-le au milieu : il y en aura deux. / Cut it in the middle and there will be two.
"""),
     ]),
    ("best_eaux", "Les eaux", "The Waters", "minecraft:nautilus_shell",
     "Des ruisseaux aux mers glacées d'Aquamirae.", "From brooks to the frozen seas of Aquamirae.", [
        ("vivantes", "Les eaux vivantes", "Living Waters", "*", """
minecraft:cod o
minecraft:salmon o
minecraft:tropical_fish o
minecraft:pufferfish o
minecraft:squid o
minecraft:glow_squid o
minecraft:dolphin o : Nage avec lui, tu iras plus vite. / Swim with it and you'll go faster.
minecraft:tadpole o
crittersandcompanions:koi_fish o
crittersandcompanions:dumbo_octopus o
crittersandcompanions:sea_bunny o
aquaculture:box_turtle o
aquaculture:arrau_turtle o
aquaculture:starshell_turtle o
upgrade_aquatic:nautilus o
upgrade_aquatic:lionfish o
upgrade_aquatic:perch o
upgrade_aquatic:pike o
upgrade_aquatic:goose o
ecologics:coconut_crab o
sullysmod:lanternfish o Poisson-lanterne
atmospheric:tetra o Tétra
upgrade_aquatic:box_jellyfish o : Magnifique. N'y touche pas. / Beautiful. Don't touch it.
upgrade_aquatic:cassiopea_jellyfish o
upgrade_aquatic:immortal_jellyfish o
"""),
        ("dangereuses", "Les eaux dangereuses", "Dangerous Waters", "*", """
minecraft:guardian k5 : Son rayon ne te lâche que si tu te caches. / Its beam only lets go if you hide.
minecraft:elder_guardian b : Trois par monument. Prends du lait contre la fatigue. / Three per monument. Bring milk for the fatigue.
upgrade_aquatic:thrasher k2
upgrade_aquatic:great_thrasher k1
upgrade_aquatic:flare k2
sullysmod:piranha k5 Piranha
"""),
        ("glacees", "Les mers glacées", "The Frozen Seas", "aquamirae", """
anglerfish k2 Baudroie
eel k1 Anguille des glaces
maw k2 Gueule des abysses
tortured_soul k3 Âme tourmentée
spinefish o Poisson-épine
golden_moth o Papillon doré
abyssal_scyphoid k1 Méduse abyssale
maze_mother b Mère du labyrinthe : Elle garde ses enfants sous la glace. / She guards her children under the ice.
captain_cornelia b Capitaine Cornelia : Elle n'a jamais quitté son navire. / She never left her ship.
"""),
     ]),
    ("best_cavernes", "Les cavernes perdues", "The Lost Caverns", "alexscaves:cave_codex",
     "Alex's Caves : six mondes sous la terre, du temps des dinosaures au royaume des bonbons.",
     "Alex's Caves: six worlds under the ground, from the age of dinosaurs to the candy kingdom.", [
        ("magnetiques", "Les grottes magnétiques", "Magnetic Caves", "alexscaves", """
teletor k2 Télétor
magnetron k1 Magnétron
boundroid k2 Boundroïde
ferrouslime k2 Ferroslime
notor o Notor : Une petite machine curieuse qui te suit des yeux. / A curious little machine that watches you.
"""),
        ("primordiales", "Les grottes primordiales", "Primordial Caves", "alexscaves", """
subterranodon o Subterranodon
vallumraptor k3 Vallumraptor : Ils chassent en bande. / They hunt in packs.
grottoceratops o Grottocératops
trilocaris o Trilocaris
tremorsaurus k1 Tremorsaure
relicheirus o Relicheirus
luxtructosaurus b Luxtructosaure : Le géant de lave. / The lava giant.
atlatitan o Atlatitan
"""),
        ("toxiques", "Les grottes toxiques", "Toxic Caves", "alexscaves", """
nucleeper k1 Nucléeper : Cours. Vraiment. / Run. Really.
radgill o Radgill
brainiac k2 Cerveaulent
gammaroach o Gammacafard
raycat o Chat radieux
tremorzilla b Tremorzilla : Plus grand que ta base. / Bigger than your base.
"""),
        ("abyssales", "Les gouffres abyssaux", "Abyssal Chasms", "alexscaves", """
lanternfish o Poisson-lanterne des abysses
sea_pig o Cochon de mer
hullbreaker b Brise-coque
gossamer_worm o Ver de gaze
tripodfish o Poisson-trépied
deep_one k3 Profond
deep_one_knight k2 Chevalier profond
deep_one_mage k2 Mage profond
mine_guardian k2 Gardien-mine
"""),
        ("oubliees", "Les creux oubliés", "Forlorn Hollows", "alexscaves", """
gloomoth o Phalène des ombres
underzealot k3 Sous-zélote
watcher k2 Guetteur
corrodent k2 Corrodent
vesper k2 Vesper
forsaken b Abandonné : Il chasse dans le noir, et il t'entend respirer. / It hunts in the dark, and it can hear you breathe.
"""),
        ("sucrees", "La cavité aux bonbons", "Candy Cavity", "alexscaves", """
sweetish_fish o Poisson gélifié
caniac k3 Caniaque
gumbeeper k2 Distributeur fou
candicorn o Licorne en sucre
gum_worm k1 Ver de gomme
caramel_cube k3 Cube de caramel
gummy_bear o Ourson gélifié
licowitch k1 Sorcière réglisse
gingerbread_man o Bonhomme en pain d'épices
"""),
     ]),
    ("best_nether_end", "Le Nether et l'End", "The Nether and the End", "minecraft:blaze_powder",
     "Ceux qui vivent dans le feu, et ceux qui vivent dans le vide.", "Those who live in fire, and those who live in the void.", [
        ("nether", "Le Nether", "The Nether", "minecraft", """
blaze r : Des boules de neige suffisent à le blesser. / Snowballs are enough to hurt it.
wither_skeleton r : Baisse le plafond à deux blocs : il ne passe plus. / Lower the ceiling to two blocks: it can't fit.
ghast r : Renvoie-lui sa boule de feu. / Send its fireball back.
magma_cube k5
piglin k5 : Un peu d'or sur toi, et la discussion est possible. / A bit of gold on you, and talks are possible.
piglin_brute k1
zombified_piglin k5
hoglin k3
zoglin k1
strider o
wither b : Trois crânes, quatre blocs de sable des âmes, et beaucoup de place. / Three skulls, four soul sand, and plenty of room.
"""),
        ("end", "L'End", "The End", "*", """
minecraft:endermite k3
minecraft:shulker r : Sa lévitation finit toujours par une chute. Garde un seau d'eau. / Its levitation always ends in a fall. Keep a water bucket.
minecraft:ender_dragon b : Les cristaux d'abord, le dragon ensuite. / Crystals first, dragon second.
endergetic:booflo o
endergetic:puff_bug o
endergetic:purpoid o Purpoïde
endergetic:brood_eetle b Eetle pondeuse
endergetic:charger_eetle k2 Eetle chargeur
endergetic:glider_eetle k2 Eetle planeur
enlightened_end:ringling o Ringling
enlightened_end:fumesplat k2 Fumesplat
enlightened_end:bouncer o Bondisseur
enlightened_end:stalker k1 Traqueur
enlightened_end:gloop o Gloop
enlightened_end:void_leviathan b Léviathan du vide
"""),
     ]),
    ("best_crepuscule", "La Forêt du crépuscule", "The Twilight Forest", "twilightforest:naga_trophy",
     "Du petit oiseau bleu à la reine des neiges.", "From the tiny bird to the Snow Queen.", [
        ("clairieres", "Les clairières", "The Clearings", "twilightforest", """
bighorn_sheep o
boar o Sanglier
deer o Cerf
dwarf_rabbit o
penguin o
raven o Grand corbeau
squirrel o Écureuil
tiny_bird o
quest_ram o : Il cherche une laine de chaque couleur. / It is looking for wool of every colour.
"""),
        ("bois", "Les bois sombres", "The Dark Woods", "twilightforest", """
kobold k5 Kobold
redcap k3 Bonnet rouge
redcap_sapper k2
hostile_wolf k3
mist_wolf k2
winter_wolf k2
hedge_spider k3
swarm_spider k5
king_spider k1
skeleton_druid k3
wraith k3 Spectre des tombes
fire_beetle k2
slime_beetle k2
pinch_beetle k2
mosquito_swarm k3
helmet_crab k2
death_tome k3 : Un livre qui mord. Pas celui-ci, rassure-toi. / A book that bites. Not this one, don't worry.
maze_slime k3
minotaur k3
upper_goblin_knight k2
"""),
        ("forteresses", "Tours et forteresses", "Towers and Strongholds", "twilightforest", """
lower_goblin_knight k2
blockchain_goblin k2
armored_giant k1
giant_miner k1
troll k2 Troll
towerwood_borer k3
carminite_golem k2
carminite_broodling k3
carminite_ghastling k2 Bébé ghast de carminite
carminite_ghastguard k2 Ghast gardien de carminite
snow_guardian k2
stable_ice_core k2
unstable_ice_core k2
ice_crystal k2
yeti k3
"""),
        ("boss", "Les seigneurs du crépuscule", "Lords of Twilight", "twilightforest", """
naga b : Dans sa cour de pierre. Esquive ses charges. / In its stone courtyard. Dodge its charges.
lich b Liche : Renvoie-lui ses propres projectiles. / Knock its own bolts back at it.
minoshroom b Minochampi
hydra b : Vise les gueules ouvertes. / Aim for the open mouths.
knight_phantom k6 : Ils sont six, et ils gardent le même secret. / There are six, and they guard the same secret.
ur_ghast b Ur-Ghast : Ses larmes sont brûlantes. / Its tears burn.
alpha_yeti b
snow_queen b
"""),
     ]),
    ("best_ciel", "Le ciel et les étoiles", "The Sky and the Stars", "minecraft:feather",
     "Les îles de l'Aether, puis les planètes d'Ad Astra.", "The islands of the Aether, then the planets of Ad Astra.", [
        ("aether", "Les îles de l'Aether", "Islands of the Aether", "aether", """
phyg o Phyg
flying_cow o Vache volante
sheepuff o Moutonuage
moa o Moa : Fais éclore un œuf, et tu auras une monture qui plane. / Hatch an egg and you'll have a gliding mount.
aerbunny o Lapin des nuages : Pose-le sur ta tête, il amortit ta chute. / Put it on your head: it softens your fall.
aerwhale o Baleine du ciel
blue_swet k3 Swet bleu
golden_swet k3 Swet doré
aechor_plant k2 Plante aechor
cockatrice k3 Cockatrice
zephyr k3 Zéphyr : Son souffle te pousse dans le vide. / Its breath pushes you into the void.
whirlwind o Tourbillon
evil_whirlwind k2 Tourbillon maléfique
deep_aether:windfly o Mouche du vent
"""),
        ("donjons", "Les donjons de l'Aether", "Aether Dungeons", "aether", """
mimic k2 Mimic
sentry k3 Sentinelle
valkyrie k5 Valkyrie : Dix médailles, et leur reine accepte le duel. / Ten medals, and their queen accepts a duel.
fire_minion k3 Serviteur de feu
slider b Le Glisseur : Seule une pioche lui fait mal. / Only a pickaxe can hurt it.
valkyrie_queen b Reine des valkyries
sun_spirit b Esprit du soleil : Renvoie-lui ses boules de glace. / Hit its ice balls back at it.
"""),
        ("profond", "L'Aether profond", "The Deep Aether", "deep_aether", """
quail o Caille
aerglow_fish o Poisson lumineux
venomite k2 Venimite
"""),
        ("planetes", "Les planètes", "The Planets", "ad_astra", """
lunarian o
lunarian_wandering_trader o
corrupted_lunarian k3
star_crawler k2
martian_raptor k3
mogler k2
zombified_mogler k2
pygro o
pygro_brute k2
zombified_pygro k2
sulfur_creeper k3
glacian_ram o
"""),
     ]),
    ("best_profondeurs", "Les mondes du dessous", "The Worlds Below", "undergarden:catalyst",
     "L'Undergarden, l'Otherside et la dimension des abeilles.", "The Undergarden, the Otherside and the bee dimension.", [
        ("undergarden", "L'Undergarden", "The Undergarden", "undergarden", """
dweller o Habitant
gloomper o Gloomper
mog o Mog
smog_mog o Mog des fumées
scintling o Scintelle
gwibling o Gwibling
gwib k2 Gwib
brute k2 Brute
sploogie k2 Sploogie
nargoyle k2 Nargouille
muncher k2 Croqueur
rotling k5 Pourrisson
rotwalker k3 Marcheur pourri
rotbeast k2 Bête pourrie
stoneborn o Pierreux : Il commerce, si tu restes poli. / It trades, if you stay polite.
forgotten k2 Oublié
forgotten_guardian b Gardien oublié
"""),
        ("otherside", "L'Otherside", "The Otherside", "deeperdarker", """
shattered k5
sculk_snapper k3
sculk_leech k5
sculk_centipede k3
shriek_worm k2
sludge k2 Vase de sculk
angler_fish k2 Baudroie de sculk
stalker b
"""),
        ("abeilles", "Le royaume des abeilles", "The Bee Realm", "the_bumblezone", """
variant_bee o Abeille d'ailleurs
beehemoth o Abeillémoth : Gagne sa confiance avec du miel, et il te portera. / Win its trust with honey and it will carry you.
honey_slime o Slime de miel
rootmin o Rootmin
bee_queen o Reine des abeilles
"""),
        ("cavernes", "Les cavernes étranges", "Strange Caverns", "*", """
galosphere:sparkle o Étincelle
galosphere:specterpillar o Spectrenille
galosphere:spectre o Spectre lumineux
galosphere:berserker k1 Berserker
galosphere:preserved k2 Préservé
yungscavebiomes:ice_cube k3 Cube de glace
yungscavebiomes:sand_snapper k2 Croqueur des sables
sullysmod:bouldering_zombie k3 Zombie grimpeur
sullysmod:jungle_spider k3 Araignée de la jungle
quark:toretoise o : Du minerai pousse sur son dos. / Ore grows on its back.
quark:forgotten k1
quark:wraith k3
"""),
     ]),
    ("best_pillards", "Pillards et marchands", "Raiders and Traders", "minecraft:crossbow",
     "Ceux qui viennent prendre, et ceux qui viennent vendre.", "Those who come to take, and those who come to trade.", [
        ("illageois", "Les illageois", "The Illagers", "*", """
minecraft:pillager r : Celui qui porte une bannière annonce un raid. / The one with a banner brings a raid.
minecraft:vindicator k3
minecraft:evoker k1 : Il laisse un totem d'immortalité. / It leaves a totem of undying.
minecraft:vex k3
minecraft:ravager k1
savage_and_ravage:griefer k2 Saboteur
savage_and_ravage:executioner k1 Bourreau
savage_and_ravage:iceologer k1 Glaciologue
savage_and_ravage:trickster k1 Farceur
savage_and_ravage:skeleton_villager k3
conjurer_illager:conjurer b
hunters_return:hunter k2
immersiveengineering:fusilier k2 Fusilier
immersiveengineering:commando k2 Commando
immersiveengineering:bulwark k1 Rempart
savage_and_ravage:creepie k3
"""),
        ("envahisseurs", "Les envahisseurs des colonies", "Colony Raiders", "minecolonies", """
barbarian k3 : Ils viennent quand ta colonie devient prospère. / They come once your colony prospers.
archerbarbarian k3
chiefbarbarian k1
pirate k3
archerpirate k3
chiefpirate k1
drownedpirate k3
drownedarcherpirate k3
drownedchiefpirate k1
amazon k3
amazonspearman k3
amazonchief k1
mummy k3
archermummy k3
pharao k1
shieldmaiden k3
norsemenarcher k3
norsemenchief k1
"""),
        ("marchands", "Marchands et gardes", "Traders and Guards", "*", """
goblintraders:goblin_trader o Marchand gobelin : Il se cache sous la terre et aime les pommes. / It hides underground and likes apples.
goblintraders:vein_goblin_trader o Marchand gobelin des veines
guardvillagers:guard o
railways:conductor o
supplementaries:red_merchant o
minecolonies:citizen o Habitant : Il travaille pour toi. Apprends son prénom. / They work for you. Learn their name.
ribbits:ribbit o Ribbit : Le soir, au marais, ils donnent un concert. / In the evening, in the swamp, they give a concert.
vinery:mule o
"""),
     ]),
    ("best_legendes", "Les créatures de légende", "Creatures of Legend", "mowziesmobs:sol_visage",
     "Mowzie's Mobs, Terramity, Sons of Sins et les bêtes nées de la magie.",
     "Mowzie's Mobs, Terramity, Sons of Sins and the beasts born of magic.", [
        ("mowzie", "Les mythes de Mowzie", "Mowzie's Myths", "mowziesmobs", """
foliaath k2 : Une plante, jusqu'à ce que tu passes à côté. / A plant, until you walk past.
grottol o
lantern o
bluff k2 Bluff
naga k1
umvuthana k3 Umvuthana
umvuthana_raptor k2 Umvuthana raptor
elokosa_howler k1 Hurleur elokosa
ferrous_wroughtnaut b : Frappe dans le dos, juste après son coup. / Strike from behind, right after it swings.
frostmaw b : Elle dort. Tu peux encore changer d'avis. / It's asleep. You can still change your mind.
umvuthi b Umvuthi, le Soleil : Son masque commande la lumière du jour. / His mask commands daylight.
sculptor b Le Sculpteur : Il garde le sommet de sa tour. / He guards the top of his tower.
"""),
        ("peches", "Les fils des péchés", "Sons of Sins", "sons_of_sins", """
grub k3
gulber k2
kelvin k2
nibbler k3
devourer k2
guzzler k2
ditched k2
prowler k2
curse k2
butcher k1
wistiver k1
walking_bed k1 : Réfléchis bien avant de te coucher. / Think twice before lying down.
ether_ghost k2
blud k2
"""),
        ("terramity", "Les caprices de Terramity", "Terramity's Whims", "terramity", """
echo_bug k2 Insecte-écho
elite_skeleton k3 Squelette d'élite
cave_gnome o Gnome des cavernes
gob k2 Gob
thunker k2 Thunker
megabite k2 Mégamorsure
conjurling k2 Conjurlin
dungeon_sentry k2 Sentinelle de donjon
dungeon_effigy k2 Effigie de donjon
duskrok k1 Duskrok
hellrok k1 Hellrok
gatmancer k1 Gatmancien
virtue k1 Vertu
blue_fairy o Fée bleue
green_fairy o Fée verte
pink_fairy o Fée rose
super_sniffer b Super renifleur
ultra_sniffer b Ultra renifleur
uvogre b Uvogre
trial_guardian b Gardien des épreuves
gundalf b Gundalf
terramity:royal_gnome k1 Gnome royal
terramity:enchanter_merlin o Merlin l'enchanteur
terramity:sorceress_circe o Circé la sorcière
"""),
        ("arcanes", "Nés de la magie", "Born of Magic", "*", """
ars_nouveau:starbuncle o : Offre-lui des pépites d'or, il rangera ta base. / Give it gold nuggets and it will tidy your base.
ars_nouveau:whirlisprig o
ars_nouveau:drygmy o
ars_nouveau:wilden_hunter k3
ars_nouveau:wilden_stalker k3
ars_nouveau:wilden_guardian k3
ars_nouveau:wilden_boss b : Un rituel l'appelle. Prépare la place. / A ritual calls it. Make some room.
embers:ancient_golem k2 Golem ancien
brewery:beer_elemental k1 Élémentaire de bière
artifacts:mimic k1 : Ce coffre a des dents, et souvent un artefact. / That chest has teeth, and often an artifact.
ars_nouveau:wixie o
ars_nouveau:bookwyrm o
ars_nouveau:amethyst_golem o
ars_elemental:siren_entity o
ars_elemental:fire_mage k2
ars_elemental:water_mage k2
ars_elemental:air_mage k2
ars_elemental:earth_mage k2
"""),
     ]),
]

RANGS = (("", 10), (" II", 50), (" III", 150))


def _creature(M, c, ns, ligne):
    """Cree la ou les quetes d'une creature ; renvoie (mode, cles des quetes)."""
    tete, _, phrase = ligne.partition(" : ")
    morceaux = tete.split(None, 2)
    ent, mode, nom_fr = morceaux[0], morceaux[1], morceaux[2].strip() if len(morceaux) > 2 else None
    if ":" not in ent:
        ent = f"{ns}:{ent}"
    if ent not in DONNEES:
        raise SystemExit(f"bestiaire : creature inconnue {ent}")
    d = DONNEES[ent]
    cle = ent.replace(":", ".")
    if d.get("jeu"):  # le mod (ou le jeu) a deja le nom en francais et en anglais
        if nom_fr:
            raise SystemExit(f"bestiaire : nom francais deja fourni par le mod pour {ent}")
        nom = "{entity." + cle + "}"
    else:
        if not nom_fr:
            raise SystemExit(f"bestiaire : nom francais manquant pour {ent} ({d['en']})")
        nom = M.tr(f"mob.{cle}", nom_fr, d["en"])
    desc = []
    if phrase:
        fr, _, en = phrase.partition(" / ")
        desc += [M.tr(f"q.{c.key}.{cle}.f", "&7&o" + fr.strip(), "&7&o" + en.strip()), ""]
    if d.get("vie"):
        vie = M.T("&cVie :&r", "&cHealth:&r") + f" {d['vie'] / 2:g} ❤"
        if mode != "o" and d.get("degats"):
            vie += "   " + M.T("&cAttaque :&r", "&cAttack:&r") + f" {d['degats'] / 2:g} ❤"
        desc.append(vie)
    if d.get("biomes"):
        desc.append(M.T("&aOù :&r", "&aWhere:&r") + " " + ", ".join("{" + b + "}" for b in d["biomes"]))
    if d.get("butin"):
        desc.append(M.T("&eLaisse :&r", "&eDrops:&r") + " " + ", ".join("{" + b + "}" for b in d["butin"]))
    if mode == "o":
        desc.append(M.T("&7Approche-toi à trois pas et regarde-la.", "&7Come within three steps and look at it."))
    don = d.get("don")  # l'objet le plus courant qu'elle laisse
    icone = d.get("oeuf") or don or ("minecraft:spyglass" if mode == "o" else "minecraft:skeleton_skull")
    if mode == "o":
        rec = [M.r_table("butin_faune"), M.r_xp(10)]
        return mode, [c.mob(cle, nom, M.observe(ent, icone), (), desc, icone, rec, "rsquare", 1.0)]
    if mode == "b":
        rec = [M.r_choix("choix_chasse"), M.r_sac("butin_chasse_epique"), M.r_xp(150)]
        return mode, [c.mob(cle, nom, M.kill(ent, 1, icone), (), desc, icone, rec, "hexagon", 1.5)]
    if mode == "r":
        cles = []
        for n, (suffixe, nombre) in enumerate(RANGS):
            rec = [M.r_item(don, 8 * (n + 1))] if don and n < 2 else []
            rec += [[M.r_table("butin_chasse"), M.r_xp(20)], [M.r_table("butin_chasse_rare"), M.r_xp(60)],
                    [M.r_choix("choix_chasse"), M.r_sac("butin_chasse_epique"), M.r_xp(150)]][n]
            cles.append(c.mob(cle + (f".r{n + 1}" if n else ""), nom + suffixe, M.kill(ent, nombre, icone),
                              cles[-1:], desc if n == 0 else [], icone, rec,
                              (None, "octagon", "hexagon")[n], (1.0, 1.0, 1.25)[n]))
        return mode, cles
    nombre = int(mode[1:])
    rec = [M.r_item(don, 4 if nombre > 1 else 2)] if don else []
    rec += [M.r_table("butin_chasse" if nombre > 1 else "butin_chasse_rare"), M.r_xp(15 + 5 * nombre)]
    return mode, [c.mob(cle, nom, M.kill(ent, nombre, icone), (), desc, icone, rec, None, 1.0)]


def _chapitre(spec):
    cle, titre_fr, titre_en, icone, sfr, sen, sections = spec

    def fabrique(M):
        c = M.chap(cle, "equinoxe_bestiaire", titre_fr, titre_en, icone, sfr, sen, True)
        c.manual = True
        haut = 0.0
        for n, (skey, tfr, ten, ns, texte) in enumerate(sections):
            c.sec(tfr, ten)
            fiches = [_creature(M, c, ns, ligne.strip()) for ligne in texte.strip().splitlines()]
            # les monstres a trois rangs forment des colonnes qui montent, facon tableau de primes d'ATM
            colonnes = [q for m, q in fiches if m == "r"]
            simples = [q[0] for m, q in fiches if m not in ("r", "b")]
            boss = [q[0] for m, q in fiches if m == "b"]
            y = haut
            for k, cles in enumerate(colonnes):
                for rang, q in enumerate(cles):
                    c.poser(q, k * 1.5, y + 3.0 - rang * 1.5)
            if colonnes:
                y += 4.75
            large = 10
            for k, q in enumerate(simples):
                c.poser(q, (k % large) * 1.5, y + (k // large) * 1.4)
            if simples:
                y += ((len(simples) - 1) // large + 1) * 1.4 + 0.15
            for k, q in enumerate(boss):
                c.poser(q, k * 2.0 + 0.25, y + 0.3)
            if boss:
                y += 2.0
            fiches_1 = [q[0] for _, q in fiches]
            assez = max(2, round(len(fiches_1) * 0.6))
            milieu = (haut + y - 1.4) / 2
            fin = c.mob(f"prix_{skey}", M.T(f"Le prix : {tfr}", f"The Prize: {ten}"),
                        M.t_check("Je prends mon prix", "I'll take my prize"), fiches_1,
                        [M.T("&7&oUn carnet bien rempli mérite récompense.", "&7&oA well-filled notebook deserves a reward."), "",
                         M.T(f"Il faut {assez} fiches de cette section sur {len(fiches_1)}. Les rangs II et III ne comptent pas.",
                             f"You need {assez} of this section's {len(fiches_1)} entries. Ranks II and III do not count.")],
                        "ftbquests:lootcrate", [M.r_choix("choix_bestiaire"), M.r_sac("butin_chasse_epique"), M.r_xp(200)],
                        "hexagon", 2.0, assez=assez)
            c.poser(fin, 17.0, milieu)
            c.embleme(n, -2.2, milieu)
            haut = y + 1.6
        return c

    fabrique.__name__ = cle
    return fabrique


CHAPITRES = [_chapitre(s) for s in LIVRE]
