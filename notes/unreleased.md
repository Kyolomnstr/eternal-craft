### Refonte du livre de quêtes

- **Chapitres terminés en vert** : dans la liste des chapitres, la couleur montre où tu en es :
  **blanc** = pas commencé, **cyan** = commencé, **vert** = terminé. Les couleurs des voies (orange Soleil,
  bleu Lune, or Équinoxe) restent sur les groupes, les sections et dans les quêtes.
- **Nouvelle mise en page, façon ATM10 / AllTheMons** : chaque section est un arbre qui pousse vers la droite,
  les sections se suivent de gauche à droite le long d'une ligne, avec leur emblème numéroté. Chaque section a
  une seule entrée, les traits qui traversaient tout le chapitre sont cachés (le prérequis reste, il est
  indiqué dans la quête), et les quêtes avec beaucoup de branches sont rangées en blocs compacts.
- **Ordre de progression corrigé** :
  - Forêt du Crépuscule (chapitre et boss) : Naga → Liche → Minoshroom → Hydre → chevaliers fantômes →
    Ur-Ghast, et de l'autre côté Liche → Yéti Alpha → Reine des neiges. La carminite (tours sombres) vient
    après les chevaliers fantômes. Nouvelle quête : vaincre la Reine des neiges. La quête finale demande
    l'Ur-Ghast et la Reine des neiges.
  - Mekanism : les circuits (avancé, élite, ultime) et les améliorations sont dans le bon ordre, le générateur
    à gaz vient après le séparateur électrolytique.
  - Botania : l'orchidée à minerais vient après l'acier de terre.
- **Nouveau groupe : « L'Équinoxe : le grand recueil »**, des quêtes « collectionne tout » rangées par
  paliers comme dans ATM10 : l'armurerie (toutes les armures, une ligne par panoplie, 4 paliers jusqu'à
  Terramity), l'arsenal (outils et armes, une ligne par matériau), l'herbier (fleurs du monde, de Biomes O'
  Plenty et les 16 fleurs mystiques), l'aquarium (tous les poissons), la grande table (tous les plats de
  Farmer's Delight), la discothèque (tous les disques) et la salle des trophées (trophées et reliques de
  boss). Les petits carrés sont optionnels et se valident dès que l'objet est dans ton inventaire.
- **Plus de quêtes pour la Voie de la Lune** : Ars Nouveau (tous les glyphes, glyphes d'Ars Elemental, focus
  des écoles, familiers, roue du Starbuncle d'Ars Creo), Botania (toutes les fleurs à mana, toutes les fleurs
  utiles, les 16 runes), Malum (les neuf esprits), Hexerei (mandragore, belladone, herbes séchées),
  Enchantements (toutes les étagères et tous les tomes d'Apotheosis), avec une quête finale par chapitre.
- Le livre passe de 46 chapitres et 1252 quêtes à **53 chapitres et 2350 quêtes**, toujours en français et en
  anglais.
- **Choisir la langue** : changer de langue en pleine partie recharge toutes les ressources du pack et peut
  faire manquer de mémoire au jeu. Choisis la langue une fois, depuis le menu principal (Options → Langue),
  puis relance le jeu si besoin. *(EN: changing the language in-game reloads every resource and can run the
  game out of memory; pick it once from the main menu, then restart if needed.)*
- **Ta progression est conservée** : les quêtes existantes gardent leur identifiant. Certaines ont de
  nouveaux prérequis ; comme le livre est en progression libre, tu peux quand même les valider.

#### Repartir de zéro dans les quêtes (facultatif)

Si vous préférez redécouvrir le nouveau livre depuis le début :

1. Arrête le serveur et **fais une sauvegarde du monde** (copie du dossier du monde).
2. Dans le dossier du monde du serveur, supprime le dossier **`ftbquests`** : il contient la progression des
   équipes (un fichier par équipe). Ne touche pas à `config/ftbquests` (c'est le livre lui-même).
3. Relance le serveur : tout le monde repart de la première quête. Les objets déjà obtenus restent dans les
   inventaires, et les quêtes « avoir l'objet » se revalideront d'elles-mêmes.

En solo, c'est le même dossier `ftbquests` dans `saves/<ton monde>`. Pour une seule personne sans tout
effacer, un opérateur peut utiliser `/ftbquests change_progress <joueur> reset <id du chapitre>`.

### Sauvegardes automatiques du serveur

Simple Backups (déjà dans le pack) est réglé pour un serveur qui tourne longtemps :

- une sauvegarde complète **toutes les 6 heures**, en zip compressé ;
- seulement s'il y a eu des joueurs depuis la dernière sauvegarde (pas de sauvegarde quand le serveur est vide) ;
- **2 sauvegardes gardées au maximum** : la plus ancienne est supprimée quand une nouvelle est faite.

Les sauvegardes sont dans le dossier **`simplebackups`**, à la racine du serveur (à côté du dossier du monde).
**Restaurer une sauvegarde** : arrête le serveur, renomme le dossier du monde actuel (par exemple
`world-avant-restauration`), décompresse le zip voulu à la place, vérifie que le dossier obtenu porte le nom
du monde (`level-name` dans `server.properties`), puis relance le serveur.

### Thème visuel Eternal Craft

Les trois packs graphiques hérités de Valhelsia sont remplacés par des packs Eternal Craft aux couleurs de
l'équinoxe :

- **Eternal Craft UI** : boutons et barre d'objets en bleu lune, survol et case sélectionnée en orange soleil.
- **Eternal Craft Paintings** : 18 nouvelles peintures dessinées pour le pack (soleil, lune, équinoxe, mer,
  forêt, montagnes, aurores...). Elles gardent les mêmes noms et les mêmes tailles que les anciennes : **les
  tableaux déjà accrochés restent en place**, seule l'image change. Ce pack est activé d'office.
- **Eternal Craft Assets** : remplace « Valhelsia Assets » (noms d'aliments du jeu de base), activé d'office.

Le logo et le menu principal ne changent pas. Sur une installation existante, Minecraft garde ta liste de
packs : si les boutons ne sont pas bleus, active **Eternal Craft UI** dans **Options → Packs de ressources**.

### Un seul mod de neige

**Snow Under Trees** est retiré : **Snow Real Magic** fait déjà tomber la neige sur les plantes, les dalles,
les escaliers et les clôtures. Snow Under Trees n'ajoute aucun bloc, donc rien ne disparaît du monde (vérifié
sur le monde de test : aucune entrée de registre perdue). Snow Real Magic, lui, reste : il pose ses propres
blocs enneigés dans le monde.
