### Mise a jour automatique (packwiz)

Le pack se met maintenant a jour tout seul a chaque lancement, depuis ce depot GitHub.

- **Client** : importe `EternalCraft-client-x.y.z.zip` dans Prism Launcher (Ajouter une instance > Importer).
  Au premier lancement, tous les mods se telechargent, puis chaque lancement recupere les nouveautes.
- **Serveur** : decompresse `EternalCraft-server-x.y.z.zip` et lis `LISEZMOI.txt`. Le script de demarrage
  installe Forge, met les mods a jour (sans les mods purement client) puis lance le serveur.
- 49 mods purement visuels ou d'interface (shaders, minimap, menus, animations...) ne sont installes que cote client.

### Choix de contenu

- Retires : Refined Storage et ses Addons, LR Tactical, Ender Storage, Little Logistics, Apocalyptic Arsenal,
  Controllable, Essential, AmbientSounds, Lapis Reserve, Tough As Nails, ColonyWeb.
- Ajoutes : Figura, Panic Figura. Productive Trees reactive, et exclu d'Every Compat.
- Reglages conseilles : distance de rendu 10, distance de simulation 6.