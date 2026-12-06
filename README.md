# Eternal Craft

Modpack Minecraft 1.20.1 (Forge) pensé pour être joué sur des années, seul ou entre amis.
Base de départ : Valhelsia 6.

## Installer dans Prism Launcher

1. Ouvre la page [Releases](../../releases) et télécharge `EternalCraft-x.y.z.zip` de la dernière version.
2. Dans Prism Launcher : **Ajouter une instance** > **Importer** > choisis le zip > **OK**.
3. Prism télécharge les mods tout seul. Si certains auteurs bloquent le téléchargement automatique,
   Prism ouvre une fenêtre avec les liens : télécharge-les dans ton dossier Téléchargements et Prism les détecte.
4. Prévoir 8 Go de RAM pour l'instance (Modifier > Paramètres > Mémoire).

Chaque release est accompagnée de ses notes de version, et l'historique complet est dans [CHANGELOG.md](CHANGELOG.md).

## Mettre à jour une instance existante

Importe le nouveau zip comme nouvelle instance, puis copie ton dossier `saves/` (tes mondes) depuis l'ancienne.
Fais une sauvegarde de tes mondes avant de changer de version.

## Ce que contient le dépôt

| Chemin | Rôle |
| --- | --- |
| `minecraft/config`, `defaultconfigs`, `kubejs`, `resourcepacks`, `shaderpacks`, `global_packs`, `tacz` | Contenu du pack (configs, scripts, packs) |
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
