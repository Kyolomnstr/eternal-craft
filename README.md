# Eternal Craft

Modpack Minecraft 1.20.1 (Forge) pensé pour être joué sur des années, seul ou entre amis.
Base de départ : Valhelsia 6.

## Installer (joueurs)

1. Ouvre la page [Releases](../../releases) et télécharge `EternalCraft-client-x.y.z.zip` de la dernière version.
2. Dans Prism Launcher : **Ajouter une instance** > **Importer** > choisis le zip > **OK**.
3. Lance l'instance. Au premier lancement, la fenêtre de packwiz télécharge tous les mods et les configs
   (quelques minutes). Si un auteur interdit le téléchargement automatique, packwiz affiche le lien :
   télécharge le fichier et relance.
4. Prévoir 8 à 9 Go de RAM pour l'instance (Modifier > Paramètres > Mémoire).

**Mises à jour** : à chaque lancement, l'instance récupère toute seule la dernière version du pack publiée ici.
Fais quand même une sauvegarde de tes mondes de temps en temps.

## Héberger un serveur

Télécharge `EternalCraft-server-x.y.z.zip`, décompresse-le et suis `LISEZMOI.txt`. Le script `start.bat` / `start.sh`
installe Forge, met le pack à jour à chaque démarrage (sans les mods purement client) et lance le serveur. Java 17 requis.

## Crédits

Base : [Valhelsia 6](https://www.curseforge.com/minecraft/modpacks/valhelsia-6) (menus, packs de ressources Valhelsia).
Shaders : Complementary Reimagined / Unbound et Spooklementary, par Complementary Development
(redistribués selon leur licence ; tout problème lié à leur usage dans ce pack relève de l'auteur du pack).
MakeUp - Ultra Fast, par Javier Garduño (LGPL 3.0).
Packs de ressources de xali (CC BY-NC 4.0).

## Ce que contient le dépôt

| Chemin | Rôle |
| --- | --- |
| `minecraft/config`, `defaultconfigs`, `kubejs`, `resourcepacks`, `shaderpacks`, `global_packs`, `tacz` | Contenu du pack (configs, scripts, packs) |
| `pack/` | Le pack au format packwiz, lu par les instances à chaque lancement |
| `modlist.json` | Liste exacte des mods (source, id, version, empreinte sha1) |
| `mmc-pack.json` | Version de Minecraft et de Forge |
| `CHANGELOG.md` | Historique des versions |
| `notes/unreleased.md` | Notes écrites à la main pour la prochaine version |
| `tools/` | Scripts de construction et de publication |

Les jars des mods, les mondes, les logs, les crash reports et les sauvegardes ne sont jamais versionnés.

## Publier une version (mainteneur)

Depuis la racine de l'instance Prism :

```powershell
powershell -File tools\release.ps1 -Version 0.2.0
```

Le script met à jour `modlist.json`, construit le zip au format CurseForge (que Prism importe),
génère le changelog (mods ajoutés, retirés, mis à jour, configs modifiées) en comparant avec la version
précédente, puis crée le commit, le tag et la release GitHub. Il faut Python 3.11+ et la CLI `gh` connectée.

Les mods installés depuis CurseForge sont référencés par leur id. Ceux venant de Modrinth ou ajoutés
à la main sont embarqués directement dans le zip.
