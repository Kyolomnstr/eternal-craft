# 14 – Audit de la progression et des langues du livre de quêtes (0.11.1)

Audit fait sur le livre 0.11.0 (72 chapitres, 3 180 quêtes), corrigé dans le générateur (`tools/quetes*.py`).
Après correction : 72 chapitres, 3 176 quêtes. Les quêtes gardent leurs identifiants : seuls leurs dépendances,
leur place, et pour les quêtes impossibles leur objet changent.

Méthode : un graphe d'obtention construit à partir des vraies recettes du serveur (50 745 recettes, 1 985 tags),
des tables de butin de tous les mods, de la génération du monde et des apparitions de créatures. Pour chaque quête,
on retire tout ce que demandent les quêtes placées après elle, et on regarde si son objet reste obtenable.

## 1. Mélange anglais / français

| Type | Trouvés | Corrigés |
|---|---|---|
| Titres de chapitre dessinés en FR + EN dans la même image | 71 (58 avec deux noms différents) | 71 |
| Titres de section dessinés en FR + EN (bannières, cadres numérotés) | 329 (313 avec deux noms différents) | 329 |
| Français dans en_us.json | 0 (1 faux positif : « S'Mog ») | – |
| Anglais dans fr_fr.json | 0 (38 faux positifs : noms de mods, « or » = métal) | – |
| Clés présentes dans une seule langue | 0 | – |
| Texte écrit en dur dans les chapitres (.snbt) | 0 (26 faux positifs : chiffres romains II/III) | – |
| Autres images (bannières, décors, cadres, vignettes, flèches) | 0 texte | – |

Correction : chaque image avec texte existe en deux fichiers de même taille, `chapitres/X.png` (anglais, cité par
le livre) et `chapitres/fr_fr/X.png` (français). Le script `kubejs/client_scripts/quetes_images_langue.js`
affiche la version française seulement quand le jeu est en français ; en cas d'erreur, tout reste en anglais.

Contrôle automatique ajouté (`tools/quetes_verifie.py`, lancé par `quetes.py`, qui s'arrête en cas d'erreur) :
français dans en_us, anglais dans fr_fr, clé manquante, texte en dur, image avec texte sans sa version
française ou citant `fr_fr/`, dépendance inconnue, boucle, `min_required_dependencies` trop grand, chapitre sans
quête obligatoire, objet impossible. Testé en y glissant une erreur de chaque sorte : il les voit toutes.

## 2. Blocages

| Type | Trouvés | Corrigés |
|---|---|---|
| Quête obligatoire demandant un objet impossible à obtenir | 8 | 8 |
| Quête facultative ou carré de collection impossible | 2 quêtes + 7 carrés | tous |
| Dépendance inconnue | 0 | – |
| Boucle de dépendances | 0 | – |
| `min_required_dependencies` incohérent | 0 | – |
| Chapitre sans quête obligatoire (« fini » dès la 1re quête) | 11 (+ 11 chapitres de collection presque tout facultatifs) | 22 |

Objets impossibles (recette désactivée ou cassée dans ce pack) et remplacements :
- Usines (Create) : radiance raffinée + acier d'ombre → contrôleur de vitesse + changement de vitesse séquencé.
- Forbidden Arcanus : marteau en deorum renforcé → lanternes en deorum ; outils en deorum renforcé (facultatif) → œuf du dragon arcanique.
- Undergarden : écailles du masticateur → boomgourde ; plastron mâchonné retiré de la collection.
- End : soupe de chorus → lanterne au xénon ; couteau en adamantite retiré de la collection.
- Nether (Nourished Nether) : réacteur du Nether → peau de hoglin ; étrange élixir → boue d'âmes riche.
- Abeilles : tamis à pollen (désactivé quand Productive Bees est là) → écorceuse.
- Décoration : scierie de Woodworks (désactivée dans la config) → planches de Woodworks.
- Ad Astra (facultatif) : globes (aucune recette) → drapeaux.
- Arsenal : 5 outils en deorum renforcé retirés.

Chapitres de pure collection : les 11 chapitres du bestiaire (`best_*`) et les 11 du recueil (armurerie, arsenal,
herbier, potager, arboretum, rucher, aquarium, grande table, discothèque, trophées, délices) n'ont plus de quête
facultative (921 quêtes rendues obligatoires). Raison : FTB Quests compte un chapitre comme fini quand toutes ses
quêtes obligatoires le sont, donc un chapitre sans quête obligatoire paraît fini dès la première. Les chapitres
avec une ligne principale gardent leurs à-côtés facultatifs (losanges « Collection », renifleurs de Terramity…).

## 3. Chronologie

### Terramity (ordre du guide du mod)
- Duskrok, Uvogre, Hellrok : mini-boss qui apparaissent seuls (désert, badlands, vallée des âmes ; partout, rare ; Nether), à faire quand on les croise.
- Gob (1er boss) : il suffit d'un chapeau de gnome rouge (contre un diamant) ; laisse les patrons dimlite et virentium.
- Gardien des épreuves (2e) : demande la clé de la Flèche des épreuves ; son bâton ouvre la matière noire.
- Gatmancien (facultatif) : né du sang stygien, laisse du tissu occulte.
- Vertu (facultative) : demande la lance impie (hellspec + profanum), donc placée après l'alliage hellspec ; laisse des plumes d'ange.
- Merlin et Circé : demandent le tissu occulte du Donjon chthonien (Nether).
- **Gundalf, dernier boss** : arrive à la fin du combat contre Merlin et Circé ; laisse l'antiprisme.
- Super renifleur puis ultra renifleur : défi facultatif après Gundalf, plus dur (le guide du mod place le super renifleur 2e ; c'est le seul à laisser le patron en cosmilite).

Métaux : dimlite avant iridium (l'iridium demande une pioche en dimlite), onyx et cosmilite dans l'End, hellspec
après la matière noire, nyxium / reverium / exodium après l'antiprisme et le profanum. La section des invocations
passe avant celle des métaux. Même ordre, en chaîne, dans le chapitre des boss.

### Ingrédients appris après leur usage
43 cas trouvés. 8 corrigés (la quête de l'ingrédient passe avant) : lingot ardent / larmes ardentes, moteur
électrique / bobines, chauffage à gaz et brûleur / conduits, livre de Powah / pâte diélectrique, importeurs /
interface, focus d'Ars Elemental / petit focus, faux de Malum / pierre d'âme.
33 non bloquants laissés tels quels : la plupart sont une quête centrale dont l'objet se fabrique avec des objets
de sa propre collection (fusils à pompe, cellules, modules…), ou des cas où le graphe ne peut pas trancher
(« combinaison »). Liste : voir la section 5.

## 4. À vérifier à la main (incertain)
- 229 objets sans source connue du graphe : surtout des objets donnés par le code des mods (Apotheosis, multiblocs
  d'Immersive Engineering, presses d'AE2, familiers d'Ars, esprits de Malum, échanges de la Bumblezone, TaCZ…),
  et les boss du Crépuscule / de Terramity que le graphe ne relie pas. Aucun n'a été jugé impossible sans preuve.
- Armure de pain d'épice d'Alex's Caves, armure en obsidienne de l'Aether, objets de Sons of Sins : à confirmer en jeu.
- 113 cas « section suivante » (un ingrédient demandé par une section plus loin du même chapitre), non bloquants.

## 5. Ingrédients appris après leur usage, restants (non bloquants)
ae2 « Boxed Space », « Cells, 1k to 256k », « MEGA Cells » ; airs « Clockwork Physics » ; alexscaves « Armed
Confectionery », « Magnetism » ; ars_nouveau « The Mage's Essentials » ; delices « Farmhouse Dishes », « The Cheese
Board » ; embers « The Ancient Codex » ; energie « The Batteries », « The Capacitors » ; etoiles « Rocket Engines »,
« The Cosmonaut's Kit » ; fin « Eyes of Ender » ; forbidden « Blacksmith Gavels », « The Occultist's Cabinet » ;
hexerei « The Broom Garage » ; immersive « Revolver Rounds » ; integrated « The Readers », « The Writers », « World
Tunnels » ; malum « Crucible Parts », « The Spirit Crucible » ; mekanism « Field Gear », « MekaSuit Modules », « The
Radioactive Shelf » ; nether « Salt and Silver Caves » ; reliques « Abyssal Armour », « Poseidon's Breakfast » ;
terramity « The Lightning Staff » ; terramity_tresors « Shotguns », « The Dubious Pharmacy ».

## 6. Autres corrections de la 0.11.1
- Nether's Delight : la ficelle des araignées au hachoir (`minecraft:alternative` → `minecraft:any_of`).
- Malum : 32 succès cassés remplacés par des succès vides.
- Enlightened End : cadeau de la statue sacrificielle (`minecraft:gift` → `minecraft:generic`).
