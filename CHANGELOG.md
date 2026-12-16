# Changelog Eternal Craft

## 0.11.1 (2026-12-16)

### Corrections
- **Le livre de quêtes n'affiche plus deux langues à la fois.** Les titres de chapitre et de section étaient dessinés en français et en anglais dans la même image. Ils sont maintenant en anglais par défaut, et en français seulement quand le jeu est en français.
- **Les chapitres de collection ne se marquent plus comme terminés après une seule quête** (bestiaire, recueil, potager, rucher…) : ils sont finis quand tout est réuni.
- **Terramity suit l'ordre du mod** : Gob, puis le gardien des épreuves, puis Merlin et Circé, et **Gundalf en dernier boss**. Le super renifleur et l'ultra renifleur deviennent un défi facultatif après Gundalf. Les métaux légendaires viennent après les invocations, chacun après ce qu'il demande vraiment (dimlite avant iridium, antiprisme avant nyxium, reverium et exodium).
- **Plus de quêtes impossibles** : huit quêtes demandaient un objet qu'on ne peut pas obtenir dans le pack (radiance de Create, marteau en deorum renforcé, écailles du masticateur, soupe de chorus, réacteur et élixir du Nether, tamis à pollen, scierie de Woodworks). Elles demandent maintenant un autre objet du même mod. Quelques carrés de collection impossibles sont retirés (outils en deorum renforcé, couteau en adamantite, plastron mâchonné, globes d'Ad Astra remplacés par des drapeaux).
- Huit quêtes viennent maintenant après celle qui apprend leur ingrédient (lingot ardent, moteur électrique, chauffage à gaz, brûleur, livre de Powah, importeurs d'Integrated Tunnels, focus d'Ars Elemental, faux de Malum).
- Pilote automatique de l'aéronef : les commandes `$airship` du chat fonctionnent de nouveau (Advanced Peripherals cachait le message et retirait le `$`), l'aéronef ne s'arrête plus pour « personne à bord » sur un simple ralentissement (8 vérifications d'affilée), et ses messages sont en couleur.
- Textes de Terramity corrigés : où trouver le rubis, le saphir et la topaze, et avec quoi miner l'iridium, la dimlite et le profanum.
- Le hachoir de Nether's Delight donne de nouveau de la ficelle sur les araignées.
- 32 succès cassés de Malum ne remplissent plus le journal d'erreurs.
- Le cadeau de la statue sacrificielle d'Enlightened End ne fait plus d'erreur au chargement.

### À savoir
- Ta progression est gardée : les quêtes gardent leurs identifiants, seuls leur ordre et leur place changent.
- Si tu avais déjà fait une quête qui devient obligatoire dans un chapitre de collection, elle reste faite.

### English

### Fixes
- **The quest book no longer shows two languages at once.** Chapter and section titles were drawn in French and English in the same picture. They are now in English by default, and in French only when the game is set to French.
- **Collection chapters are no longer marked complete after a single quest** (bestiary, collection book, vegetable garden, apiary…): they are done when everything has been gathered.
- **Terramity follows the mod's own order**: Gob, then the Trial Guardian, then Merlin and Circe, and **Gundalf as the last boss**. The Super Sniffer and the Ultra Sniffer become an optional challenge after Gundalf. The legendary metals come after the summonings, each one after what it really needs (dimlite before iridium, antiprism before nyxium, reverium and exodium).
- **No more impossible quests**: eight quests asked for an item that cannot be obtained in the pack (Create's refined radiance, reinforced deorum gavel, masticator scales, chorus soup, Nether reactor and elixir, pollen sifter, Woodworks sawmill). They now ask for another item from the same mod. A few impossible collection squares are removed (reinforced deorum tools, adamantite knife, masticated chestplate, Ad Astra globes replaced by flags).
- Eight quests now come after the one that teaches their ingredient (fiery ingot, electric motor, gas heater, coal burner, Powah book, Integrated Tunnels importers, Ars Elemental focus, Malum scythe).
- Airship autopilot: `$airship` chat commands work again (Advanced Peripherals hid the message and removed the `$`), the airship no longer stops for "nobody aboard" on a single lag spike (8 checks in a row), and its messages are coloured.
- Terramity texts fixed: where to find ruby, sapphire and topaz, and what is needed to mine iridium, dimlite and profanum.
- Nether's Delight's cleaver drops string from spiders again.
- 32 broken Malum advancements no longer fill the error log.
- Enlightened End's sacrificial statue gift no longer errors on load.

### Good to know
- Your progress is kept: quests keep their IDs, only their order and place change.
- If you had already done a quest that becomes required in a collection chapter, it stays done.

### Configs et scripts (896 fichiers)

<details><summary>Detail</summary>

- config/bcc-common.toml (modifie)
- config/ftbquests/quests/chapters/abeilles.snbt (modifie)
- config/ftbquests/quests/chapters/ae2.snbt (modifie)
- config/ftbquests/quests/chapters/aether.snbt (modifie)
- config/ftbquests/quests/chapters/airs.snbt (modifie)
- config/ftbquests/quests/chapters/alexscaves.snbt (modifie)
- config/ftbquests/quests/chapters/alexsmobs.snbt (modifie)
- config/ftbquests/quests/chapters/aquarium.snbt (modifie)
- config/ftbquests/quests/chapters/arboretum.snbt (modifie)
- config/ftbquests/quests/chapters/armes.snbt (modifie)
- config/ftbquests/quests/chapters/armurerie.snbt (modifie)
- config/ftbquests/quests/chapters/ars_nouveau.snbt (modifie)
- config/ftbquests/quests/chapters/arsenal.snbt (modifie)
- config/ftbquests/quests/chapters/best_alex.snbt (modifie)
- config/ftbquests/quests/chapters/best_animaux.snbt (modifie)
- config/ftbquests/quests/chapters/best_cavernes.snbt (modifie)
- config/ftbquests/quests/chapters/best_ciel.snbt (modifie)
- config/ftbquests/quests/chapters/best_crepuscule.snbt (modifie)
- config/ftbquests/quests/chapters/best_eaux.snbt (modifie)
- config/ftbquests/quests/chapters/best_legendes.snbt (modifie)
- config/ftbquests/quests/chapters/best_nether_end.snbt (modifie)
- config/ftbquests/quests/chapters/best_nuit.snbt (modifie)
- config/ftbquests/quests/chapters/best_pillards.snbt (modifie)
- config/ftbquests/quests/chapters/best_profondeurs.snbt (modifie)
- config/ftbquests/quests/chapters/bestiaire.snbt (modifie)
- config/ftbquests/quests/chapters/biomes.snbt (modifie)
- config/ftbquests/quests/chapters/boss.snbt (modifie)
- config/ftbquests/quests/chapters/botania.snbt (modifie)
- config/ftbquests/quests/chapters/bumblezone.snbt (modifie)
- config/ftbquests/quests/chapters/colonies.snbt (modifie)
- config/ftbquests/quests/chapters/create_extras.snbt (modifie)
- config/ftbquests/quests/chapters/crepuscule.snbt (modifie)
- config/ftbquests/quests/chapters/decoration.snbt (modifie)
- config/ftbquests/quests/chapters/delices.snbt (modifie)
- config/ftbquests/quests/chapters/discotheque.snbt (modifie)
- config/ftbquests/quests/chapters/elevage.snbt (modifie)
- config/ftbquests/quests/chapters/embers.snbt (modifie)
- config/ftbquests/quests/chapters/enchantements.snbt (modifie)
- config/ftbquests/quests/chapters/energie.snbt (modifie)
- config/ftbquests/quests/chapters/engrenages.snbt (modifie)
- config/ftbquests/quests/chapters/equipement.snbt (modifie)
- config/ftbquests/quests/chapters/eternite.snbt (modifie)
- config/ftbquests/quests/chapters/etoiles.snbt (modifie)
- config/ftbquests/quests/chapters/exploration.snbt (modifie)
- config/ftbquests/quests/chapters/ferme_cuisine.snbt (modifie)
- config/ftbquests/quests/chapters/fin.snbt (modifie)
- config/ftbquests/quests/chapters/forbidden.snbt (modifie)
- config/ftbquests/quests/chapters/grande_table.snbt (modifie)
- config/ftbquests/quests/chapters/herbier.snbt (modifie)
- config/ftbquests/quests/chapters/hexerei.snbt (modifie)
- config/ftbquests/quests/chapters/immersive.snbt (modifie)
- config/ftbquests/quests/chapters/integrated.snbt (modifie)
- config/ftbquests/quests/chapters/malum.snbt (modifie)
- config/ftbquests/quests/chapters/mekanism.snbt (modifie)
- config/ftbquests/quests/chapters/nether.snbt (modifie)
- config/ftbquests/quests/chapters/ordinateurs.snbt (modifie)
- config/ftbquests/quests/chapters/peche.snbt (modifie)
- config/ftbquests/quests/chapters/peches.snbt (modifie)
- config/ftbquests/quests/chapters/pneumaticcraft.snbt (modifie)
- config/ftbquests/quests/chapters/potager.snbt (modifie)
- config/ftbquests/quests/chapters/premiers_pas.snbt (modifie)
- config/ftbquests/quests/chapters/profondeurs.snbt (modifie)
- config/ftbquests/quests/chapters/qualite_vie.snbt (modifie)
- config/ftbquests/quests/chapters/rails.snbt (modifie)
- config/ftbquests/quests/chapters/reliques.snbt (modifie)
- config/ftbquests/quests/chapters/rucher.snbt (modifie)
- config/ftbquests/quests/chapters/stockage.snbt (modifie)
- config/ftbquests/quests/chapters/terramity.snbt (modifie)
- config/ftbquests/quests/chapters/terramity_tresors.snbt (modifie)
- config/ftbquests/quests/chapters/trophees.snbt (modifie)
- config/ftbquests/quests/chapters/undergarden.snbt (modifie)
- config/ftbquests/quests/chapters/usines.snbt (modifie)
- kubejs/assets/eternalcraft/lang/en_us.json (modifie)
- kubejs/assets/eternalcraft/lang/fr_fr.json (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_abeilles_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_abeilles_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_abeilles_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_abeilles_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_abeilles_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ae2_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ae2_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ae2_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ae2_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ae2_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ae2_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_aether_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_aether_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_aether_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_aether_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_aether_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_aether_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_airs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_airs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_airs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_airs_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_airs_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_airs_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexscaves_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexscaves_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexscaves_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexscaves_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexscaves_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexscaves_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexscaves_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexscaves_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexsmobs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexsmobs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_alexsmobs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_aquarium_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_aquarium_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_aquarium_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_arboretum_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_arboretum_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_arboretum_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_arboretum_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_armes_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_armes_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_armurerie_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_armurerie_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_armurerie_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_armurerie_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ars_nouveau_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ars_nouveau_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ars_nouveau_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ars_nouveau_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ars_nouveau_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ars_nouveau_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ars_nouveau_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_arsenal_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_arsenal_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_arsenal_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_arsenal_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_alex_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_alex_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_alex_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_alex_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_alex_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_animaux_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_animaux_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_animaux_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_animaux_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_animaux_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_cavernes_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_cavernes_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_cavernes_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_cavernes_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_cavernes_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_cavernes_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_ciel_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_ciel_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_ciel_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_ciel_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_crepuscule_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_crepuscule_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_crepuscule_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_crepuscule_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_eaux_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_eaux_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_eaux_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_legendes_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_legendes_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_legendes_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_legendes_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_nether_end_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_nether_end_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_nuit_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_nuit_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_nuit_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_nuit_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_pillards_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_pillards_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_pillards_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_profondeurs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_profondeurs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_profondeurs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_best_profondeurs_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bestiaire_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bestiaire_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bestiaire_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bestiaire_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bestiaire_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_biomes_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_biomes_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_biomes_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_biomes_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_8.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_boss_9.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_botania_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_botania_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_botania_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_botania_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_botania_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_botania_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_botania_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_botania_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bumblezone_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bumblezone_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bumblezone_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bumblezone_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_bumblezone_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_colonies_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_colonies_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_colonies_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_colonies_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_colonies_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_create_extras_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_create_extras_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_create_extras_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_create_extras_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_create_extras_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_crepuscule_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_crepuscule_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_crepuscule_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_crepuscule_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_crepuscule_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_crepuscule_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_decoration_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_decoration_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_decoration_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_decoration_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_delices_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_delices_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_delices_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_delices_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_discotheque_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_discotheque_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_discotheque_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_elevage_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_elevage_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_elevage_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_elevage_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_embers_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_embers_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_embers_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_embers_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_enchantements_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_enchantements_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_enchantements_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_enchantements_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_enchantements_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_enchantements_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_energie_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_energie_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_energie_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_energie_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_energie_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_engrenages_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_engrenages_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_engrenages_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_engrenages_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_engrenages_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_equipement_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_equipement_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_equipement_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_equipement_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_etoiles_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_etoiles_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_etoiles_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_etoiles_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_exploration_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_exploration_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_exploration_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ferme_cuisine_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ferme_cuisine_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ferme_cuisine_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ferme_cuisine_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ferme_cuisine_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_fin_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_fin_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_fin_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_fin_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_fin_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_fin_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_fin_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_forbidden_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_forbidden_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_forbidden_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_forbidden_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_grande_table_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_grande_table_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_herbier_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_herbier_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_herbier_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_hexerei_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_hexerei_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_hexerei_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_hexerei_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_immersive_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_immersive_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_immersive_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_immersive_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_immersive_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_integrated_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_integrated_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_integrated_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_integrated_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_malum_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_malum_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_malum_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_malum_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_malum_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_malum_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_mekanism_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_mekanism_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_mekanism_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_mekanism_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_mekanism_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_mekanism_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_mekanism_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_mekanism_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_mekanism_8.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_nether_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_nether_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_nether_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_nether_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_nether_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_nether_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_nether_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ordinateurs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ordinateurs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ordinateurs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ordinateurs_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ordinateurs_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ordinateurs_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_ordinateurs_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_peche_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_peche_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_peche_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_peche_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_peches_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_peches_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_peches_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_peches_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_pneumaticcraft_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_pneumaticcraft_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_pneumaticcraft_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_pneumaticcraft_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_pneumaticcraft_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_pneumaticcraft_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_potager_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_potager_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_potager_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_potager_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_premiers_pas_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_premiers_pas_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_profondeurs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_profondeurs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_profondeurs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_profondeurs_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_profondeurs_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_qualite_vie_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_qualite_vie_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_qualite_vie_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_qualite_vie_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_qualite_vie_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_qualite_vie_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_rails_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_rails_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_rails_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_rails_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_reliques_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_reliques_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_reliques_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_reliques_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_rucher_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_rucher_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_rucher_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_rucher_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_stockage_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_stockage_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_stockage_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_stockage_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_stockage_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_tresors_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_tresors_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_terramity_tresors_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_trophees_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_trophees_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_undergarden_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_undergarden_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_undergarden_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_undergarden_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_undergarden_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_usines_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_usines_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_usines_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_usines_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/section_usines_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_abeilles.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_ae2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_aether.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_airs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_alexscaves.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_alexsmobs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_aquarium.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_arboretum.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_armes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_armurerie.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_ars_nouveau.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_arsenal.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_alex.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_animaux.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_cavernes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_ciel.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_crepuscule.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_eaux.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_legendes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_nether_end.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_nuit.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_pillards.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_best_profondeurs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_bestiaire.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_biomes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_boss.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_botania.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_bumblezone.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_colonies.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_create_extras.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_crepuscule.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_decoration.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_delices.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_discotheque.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_elevage.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_embers.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_enchantements.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_energie.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_engrenages.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_equipement.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_eternite.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_etoiles.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_exploration.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_ferme_cuisine.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_fin.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_forbidden.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_grande_table.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_herbier.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_hexerei.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_immersive.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_integrated.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_malum.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_mekanism.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_nether.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_ordinateurs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_peche.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_peches.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_pneumaticcraft.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_potager.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_premiers_pas.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_profondeurs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_qualite_vie.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_rails.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_reliques.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_rucher.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_stockage.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_terramity.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_terramity_tresors.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_trophees.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_undergarden.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fr_fr/titre_usines.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_6.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_7.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexsmobs_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexsmobs_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexsmobs_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aquarium_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aquarium_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aquarium_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arboretum_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arboretum_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arboretum_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arboretum_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armes_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armes_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armurerie_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armurerie_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armurerie_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armurerie_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_6.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arsenal_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arsenal_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arsenal_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arsenal_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_ciel_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_ciel_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_ciel_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_ciel_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_crepuscule_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_crepuscule_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_crepuscule_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_crepuscule_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_eaux_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_eaux_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_eaux_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_legendes_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_legendes_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_legendes_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_legendes_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nether_end_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nether_end_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nuit_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nuit_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nuit_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nuit_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_pillards_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_pillards_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_pillards_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_profondeurs_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_profondeurs_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_profondeurs_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_profondeurs_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_biomes_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_biomes_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_biomes_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_biomes_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_6.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_7.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_8.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_9.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_6.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_7.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_decoration_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_decoration_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_decoration_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_decoration_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_delices_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_delices_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_delices_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_delices_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_discotheque_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_discotheque_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_discotheque_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_elevage_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_elevage_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_elevage_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_elevage_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_embers_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_embers_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_embers_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_embers_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_equipement_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_equipement_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_equipement_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_equipement_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_etoiles_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_etoiles_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_etoiles_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_etoiles_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_exploration_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_exploration_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_exploration_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_6.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_forbidden_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_forbidden_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_forbidden_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_forbidden_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_grande_table_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_grande_table_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_herbier_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_herbier_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_herbier_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_hexerei_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_hexerei_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_hexerei_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_hexerei_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_integrated_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_integrated_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_integrated_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_integrated_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_6.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_7.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_8.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_6.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_6.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peche_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peche_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peche_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peche_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peches_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peches_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peches_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peches_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_potager_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_potager_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_potager_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_potager_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_premiers_pas_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_premiers_pas_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rails_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rails_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rails_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rails_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_reliques_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_reliques_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_reliques_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_reliques_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rucher_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rucher_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rucher_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rucher_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_5.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_6.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_tresors_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_tresors_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_tresors_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_trophees_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_trophees_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_0.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_1.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_2.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_3.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_4.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_abeilles.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_aether.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_airs.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_alexscaves.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_alexsmobs.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_aquarium.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_arboretum.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_armes.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_armurerie.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_arsenal.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_alex.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_animaux.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_cavernes.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_ciel.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_crepuscule.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_eaux.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_legendes.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_nether_end.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_nuit.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_pillards.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_profondeurs.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_bestiaire.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_biomes.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_boss.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_bumblezone.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_create_extras.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_crepuscule.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_decoration.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_delices.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_discotheque.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_elevage.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_enchantements.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_energie.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_engrenages.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_equipement.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_eternite.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_etoiles.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_ferme_cuisine.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_fin.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_forbidden.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_grande_table.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_herbier.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_nether.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_ordinateurs.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_peche.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_peches.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_potager.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_premiers_pas.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_profondeurs.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_qualite_vie.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_rails.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_reliques.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_rucher.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_stockage.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_terramity_tresors.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_trophees.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_undergarden.png (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_usines.png (modifie)
- kubejs/client_scripts/quetes_images_langue.js (ajoute)
- kubejs/data/enlightened_end/loot_tables/entities/sacrifice_statue_gift.json (modifie)
- kubejs/data/malum/advancements/recipes/aluminum_from_node_blasting.json (ajoute)
- kubejs/data/malum/advancements/recipes/aluminum_from_node_smelting.json (ajoute)
- kubejs/data/malum/advancements/recipes/impetus_creation_aluminum.json (ajoute)
- kubejs/data/malum/advancements/recipes/impetus_creation_lead.json (ajoute)
- kubejs/data/malum/advancements/recipes/impetus_creation_nickel.json (ajoute)
- kubejs/data/malum/advancements/recipes/impetus_creation_osmium.json (ajoute)
- kubejs/data/malum/advancements/recipes/impetus_creation_silver.json (ajoute)
- kubejs/data/malum/advancements/recipes/impetus_creation_tin.json (ajoute)
- kubejs/data/malum/advancements/recipes/impetus_creation_uranium.json (ajoute)
- kubejs/data/malum/advancements/recipes/impetus_creation_zinc.json (ajoute)
- kubejs/data/malum/advancements/recipes/lead_from_node_blasting.json (ajoute)
- kubejs/data/malum/advancements/recipes/lead_from_node_smelting.json (ajoute)
- kubejs/data/malum/advancements/recipes/nickel_from_node_blasting.json (ajoute)
- kubejs/data/malum/advancements/recipes/nickel_from_node_smelting.json (ajoute)
- kubejs/data/malum/advancements/recipes/node_focusing_aluminum.json (ajoute)
- kubejs/data/malum/advancements/recipes/node_focusing_lead.json (ajoute)
- kubejs/data/malum/advancements/recipes/node_focusing_nickel.json (ajoute)
- kubejs/data/malum/advancements/recipes/node_focusing_osmium.json (ajoute)
- kubejs/data/malum/advancements/recipes/node_focusing_silver.json (ajoute)
- kubejs/data/malum/advancements/recipes/node_focusing_tin.json (ajoute)
- kubejs/data/malum/advancements/recipes/node_focusing_uranium.json (ajoute)
- kubejs/data/malum/advancements/recipes/node_focusing_zinc.json (ajoute)
- kubejs/data/malum/advancements/recipes/osmium_from_node_blasting.json (ajoute)
- kubejs/data/malum/advancements/recipes/osmium_from_node_smelting.json (ajoute)
- kubejs/data/malum/advancements/recipes/silver_from_node_blasting.json (ajoute)
- kubejs/data/malum/advancements/recipes/silver_from_node_smelting.json (ajoute)
- kubejs/data/malum/advancements/recipes/tin_from_node_blasting.json (ajoute)
- kubejs/data/malum/advancements/recipes/tin_from_node_smelting.json (ajoute)
- kubejs/data/malum/advancements/recipes/uranium_from_node_blasting.json (ajoute)
- kubejs/data/malum/advancements/recipes/uranium_from_node_smelting.json (ajoute)
- kubejs/data/malum/advancements/recipes/zinc_from_node_blasting.json (ajoute)
- kubejs/data/malum/advancements/recipes/zinc_from_node_smelting.json (ajoute)
- kubejs/data/nethersdelight/loot_modifiers/chopping_string.json (ajoute)

</details>

374 mods actifs.

## 0.11.0 (2026-12-12)

### Nouveautés
- **Le livre de quêtes est entièrement redessiné.** Chaque chapitre a sa bannière, son décor et ses cadres, aux couleurs de l'équinoxe : soleil orange, lune bleu violacé.
- **On voit tout de suite où aller.** Dans chaque cadre, une ligne lumineuse relie les étapes principales, et des flèches mènent au cadre suivant.
- **Les étapes principales disent comment faire** : ce qu'il faut pour fabriquer l'objet, et ce qui vient ensuite.
- **Les récompenses aident à avancer** : beaucoup d'étapes offrent des ingrédients utiles pour la suivante, et chaque chapitre se termine par un cadeau au choix.
- Nouvelle page « Comment lire le livre » dans le chapitre Bienvenue.

### Améliorations
- **Beaucoup moins de petits carrés** : 5 926 quêtes deviennent 3 180. Les variantes de couleur et les collections sont réunies dans des losanges « Collection » facultatifs, qui en cochent jusqu'à dix d'un coup.
- Un objet demandé à deux endroits ne l'est plus qu'à un seul. Le recueil renvoie aux chapitres des mods par des liens.
- Terramity est coupé en deux chapitres.
- Certaines quêtes facultatives restent cachées tant que l'étape d'avant n'est pas faite.
- Les armes uniques, les trophées, les boss et le bestiaire gardent chacun leur quête.

### À savoir
- **Avant de mettre à jour, récupère tes récompenses en attente** : celles des petits carrés réunis disparaissent avec eux.
- Ta progression est gardée. Une collection se termine quand tous ses objets ont été trouvés : si tu avais déjà fait quelques-uns de ses carrés, ils restent cochés, et il te reste les autres. Si c'était le premier carré du groupe, la collection peut déjà s'afficher comme terminée.

### English

### New
- **The quest book has been fully redesigned.** Every chapter has its own banner, scenery and frames in the colours of the equinox: orange sun, violet-blue moon.
- **You can see where to go at a glance.** In each frame a glowing line joins the main steps, and arrows lead to the next frame.
- **Main steps tell you how to do them**: what you need to craft the item, and what comes next.
- **Rewards help you move forward**: many steps give ingredients that are useful for the next one, and every chapter ends with a gift of your choice.
- New "How to Read the Book" page in the Welcome chapter.

### Improvements
- **Far fewer small squares**: 5,926 quests become 3,180. Colour variants and collections are gathered into optional "Collection" diamonds that tick up to ten items at once.
- An item asked for in two places is now asked for in only one. The collection book links to the mod chapters instead.
- Terramity is split into two chapters.
- Some optional quests stay hidden until the step before them is done.
- Unique weapons, trophies, bosses and the bestiary each keep their own quest.

### Good to know
- **Claim your pending rewards before updating**: those of the merged small squares disappear with them.
- Your progress is kept. A collection is finished once all its items have been found: if you had already done some of its squares, they stay ticked and you only need the others. If it was the first square of the group, the collection may already show as finished.

### Configs et scripts (585 fichiers)

<details><summary>Detail</summary>

- config/bcc-common.toml (modifie)
- config/ftbquests/quests/chapters/abeilles.snbt (modifie)
- config/ftbquests/quests/chapters/accueil.snbt (modifie)
- config/ftbquests/quests/chapters/ae2.snbt (modifie)
- config/ftbquests/quests/chapters/aether.snbt (modifie)
- config/ftbquests/quests/chapters/airs.snbt (modifie)
- config/ftbquests/quests/chapters/alexscaves.snbt (modifie)
- config/ftbquests/quests/chapters/alexsmobs.snbt (modifie)
- config/ftbquests/quests/chapters/aquarium.snbt (modifie)
- config/ftbquests/quests/chapters/arboretum.snbt (modifie)
- config/ftbquests/quests/chapters/armes.snbt (modifie)
- config/ftbquests/quests/chapters/armurerie.snbt (modifie)
- config/ftbquests/quests/chapters/ars_nouveau.snbt (modifie)
- config/ftbquests/quests/chapters/arsenal.snbt (modifie)
- config/ftbquests/quests/chapters/best_alex.snbt (modifie)
- config/ftbquests/quests/chapters/best_animaux.snbt (modifie)
- config/ftbquests/quests/chapters/best_cavernes.snbt (modifie)
- config/ftbquests/quests/chapters/best_ciel.snbt (modifie)
- config/ftbquests/quests/chapters/best_crepuscule.snbt (modifie)
- config/ftbquests/quests/chapters/best_eaux.snbt (modifie)
- config/ftbquests/quests/chapters/best_legendes.snbt (modifie)
- config/ftbquests/quests/chapters/best_nether_end.snbt (modifie)
- config/ftbquests/quests/chapters/best_nuit.snbt (modifie)
- config/ftbquests/quests/chapters/best_pillards.snbt (modifie)
- config/ftbquests/quests/chapters/best_profondeurs.snbt (modifie)
- config/ftbquests/quests/chapters/bestiaire.snbt (modifie)
- config/ftbquests/quests/chapters/biomes.snbt (modifie)
- config/ftbquests/quests/chapters/boss.snbt (modifie)
- config/ftbquests/quests/chapters/botania.snbt (modifie)
- config/ftbquests/quests/chapters/bumblezone.snbt (modifie)
- config/ftbquests/quests/chapters/colonies.snbt (modifie)
- config/ftbquests/quests/chapters/create_extras.snbt (modifie)
- config/ftbquests/quests/chapters/crepuscule.snbt (modifie)
- config/ftbquests/quests/chapters/decoration.snbt (modifie)
- config/ftbquests/quests/chapters/delices.snbt (modifie)
- config/ftbquests/quests/chapters/discotheque.snbt (modifie)
- config/ftbquests/quests/chapters/elevage.snbt (modifie)
- config/ftbquests/quests/chapters/embers.snbt (modifie)
- config/ftbquests/quests/chapters/enchantements.snbt (modifie)
- config/ftbquests/quests/chapters/energie.snbt (modifie)
- config/ftbquests/quests/chapters/engrenages.snbt (modifie)
- config/ftbquests/quests/chapters/equipement.snbt (modifie)
- config/ftbquests/quests/chapters/eternite.snbt (modifie)
- config/ftbquests/quests/chapters/etoiles.snbt (modifie)
- config/ftbquests/quests/chapters/exploration.snbt (modifie)
- config/ftbquests/quests/chapters/ferme_cuisine.snbt (modifie)
- config/ftbquests/quests/chapters/fin.snbt (modifie)
- config/ftbquests/quests/chapters/forbidden.snbt (modifie)
- config/ftbquests/quests/chapters/grande_table.snbt (modifie)
- config/ftbquests/quests/chapters/herbier.snbt (modifie)
- config/ftbquests/quests/chapters/hexerei.snbt (modifie)
- config/ftbquests/quests/chapters/immersive.snbt (modifie)
- config/ftbquests/quests/chapters/integrated.snbt (modifie)
- config/ftbquests/quests/chapters/malum.snbt (modifie)
- config/ftbquests/quests/chapters/mekanism.snbt (modifie)
- config/ftbquests/quests/chapters/nether.snbt (modifie)
- config/ftbquests/quests/chapters/ordinateurs.snbt (modifie)
- config/ftbquests/quests/chapters/peche.snbt (modifie)
- config/ftbquests/quests/chapters/peches.snbt (modifie)
- config/ftbquests/quests/chapters/pneumaticcraft.snbt (modifie)
- config/ftbquests/quests/chapters/potager.snbt (modifie)
- config/ftbquests/quests/chapters/premiers_pas.snbt (modifie)
- config/ftbquests/quests/chapters/profondeurs.snbt (modifie)
- config/ftbquests/quests/chapters/qualite_vie.snbt (modifie)
- config/ftbquests/quests/chapters/rails.snbt (modifie)
- config/ftbquests/quests/chapters/reliques.snbt (modifie)
- config/ftbquests/quests/chapters/rucher.snbt (modifie)
- config/ftbquests/quests/chapters/stockage.snbt (modifie)
- config/ftbquests/quests/chapters/terramity.snbt (modifie)
- config/ftbquests/quests/chapters/terramity_tresors.snbt (ajoute)
- config/ftbquests/quests/chapters/trophees.snbt (modifie)
- config/ftbquests/quests/chapters/undergarden.snbt (modifie)
- config/ftbquests/quests/chapters/usines.snbt (modifie)
- kubejs/assets/eternalcraft/lang/en_us.json (modifie)
- kubejs/assets/eternalcraft/lang/fr_fr.json (modifie)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_arcanes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_aventure.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_bibliotheque.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_braise.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_champs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_ciel.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_crepuscule.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_engrenages.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_equinoxe.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_espace.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_fin.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_fleurs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_foret.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_grotte.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_mer.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_nether.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_reseau.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_ruche.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_sculk.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/banniere_usine.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_equinoxe_bord.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_equinoxe_coin_d.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_equinoxe_coin_g.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_equinoxe_d.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_equinoxe_fond.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_equinoxe_g.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_lune_bord.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_lune_coin_d.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_lune_coin_g.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_lune_d.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_lune_fond.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_lune_g.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_soleil_bord.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_soleil_coin_d.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_soleil_coin_g.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_soleil_d.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_soleil_fond.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/cadre_soleil_g.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/chemin.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_arcanes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_aventure.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_bibliotheque.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_braise.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_champs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_ciel.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_crepuscule.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_engrenages.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_equinoxe.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_espace.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_fin.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_fleurs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_foret.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_grotte.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_mer.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_nether.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_reseau.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_ruche.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_sculk.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/decor_usine.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/fleche.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_abeilles_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ae2_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aether_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_airs_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexscaves_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexsmobs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexsmobs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_alexsmobs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aquarium_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aquarium_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_aquarium_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arboretum_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arboretum_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arboretum_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arboretum_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armes_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armes_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armurerie_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armurerie_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armurerie_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_armurerie_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ars_nouveau_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arsenal_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arsenal_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arsenal_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_arsenal_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_alex_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_animaux_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_cavernes_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_ciel_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_ciel_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_ciel_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_ciel_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_crepuscule_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_crepuscule_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_crepuscule_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_crepuscule_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_eaux_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_eaux_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_eaux_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_legendes_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_legendes_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_legendes_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_legendes_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nether_end_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nether_end_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nuit_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nuit_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nuit_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_nuit_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_pillards_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_pillards_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_pillards_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_profondeurs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_profondeurs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_profondeurs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_best_profondeurs_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bestiaire_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_biomes_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_biomes_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_biomes_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_biomes_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_8.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_boss_9.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_botania_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_bumblezone_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_colonies_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_create_extras_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_crepuscule_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_decoration_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_decoration_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_decoration_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_decoration_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_delices_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_delices_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_delices_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_delices_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_discotheque_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_discotheque_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_discotheque_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_elevage_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_elevage_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_elevage_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_elevage_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_embers_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_embers_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_embers_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_embers_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_enchantements_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_energie_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_engrenages_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_equipement_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_equipement_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_equipement_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_equipement_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_etoiles_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_etoiles_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_etoiles_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_etoiles_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_exploration_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_exploration_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_exploration_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ferme_cuisine_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_fin_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_forbidden_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_forbidden_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_forbidden_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_forbidden_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_grande_table_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_grande_table_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_herbier_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_herbier_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_herbier_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_hexerei_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_hexerei_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_hexerei_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_hexerei_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_immersive_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_integrated_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_integrated_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_integrated_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_integrated_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_malum_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_mekanism_8.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_nether_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_ordinateurs_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peche_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peche_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peche_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peche_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peches_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peches_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peches_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_peches_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_pneumaticcraft_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_potager_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_potager_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_potager_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_potager_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_premiers_pas_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_premiers_pas_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_profondeurs_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_qualite_vie_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rails_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rails_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rails_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rails_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_reliques_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_reliques_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_reliques_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_reliques_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rucher_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rucher_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rucher_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_rucher_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_stockage_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_tresors_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_tresors_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_terramity_tresors_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_trophees_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_trophees_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_undergarden_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_0.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/section_usines_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_abeilles.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_ae2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_aether.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_airs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_alexscaves.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_alexsmobs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_aquarium.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_arboretum.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_armes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_armurerie.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_ars_nouveau.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_arsenal.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_alex.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_animaux.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_cavernes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_ciel.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_crepuscule.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_eaux.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_legendes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_nether_end.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_nuit.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_pillards.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_best_profondeurs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_bestiaire.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_biomes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_boss.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_botania.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_bumblezone.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_colonies.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_create_extras.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_crepuscule.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_decoration.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_delices.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_discotheque.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_elevage.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_embers.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_enchantements.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_energie.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_engrenages.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_equipement.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_eternite.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_etoiles.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_exploration.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_ferme_cuisine.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_fin.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_forbidden.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_grande_table.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_herbier.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_hexerei.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_immersive.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_integrated.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_malum.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_mekanism.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_nether.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_ordinateurs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_peche.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_peches.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_pneumaticcraft.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_potager.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_premiers_pas.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_profondeurs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_qualite_vie.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_rails.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_reliques.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_rucher.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_stockage.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_terramity.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_terramity_tresors.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_trophees.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_undergarden.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/titre_usines.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_arcanes.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_aventure.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_bibliotheque.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_braise.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_champs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_ciel.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_crepuscule.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_engrenages.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_equinoxe.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_espace.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_fin.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_fleurs.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_foret.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_grotte.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_mer.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_nether.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_reseau.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_ruche.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_sculk.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/chapitres/vignette_usine.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_1.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_10.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_2.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_3.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_4.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_5.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_6.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_7.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_8.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_9.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_1.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_10.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_2.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_3.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_4.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_5.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_6.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_7.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_8.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/lune_9.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_1.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_10.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_2.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_3.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_4.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_5.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_6.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_7.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_8.png (supprime)
- kubejs/assets/eternalcraft/textures/quests/soleil_9.png (supprime)

</details>

374 mods actifs.

## 0.10.1 (2026-12-12)

- **Armures et outils regroupés** : une seule quête par armure complète, et une seule par lot d'outils
  (pioche, hache, pelle, houe). L'épée garde sa propre quête, comme les autres armes.
  163 quêtes en remplacent 633, et le livre passe de 6 396 à 5 926 quêtes.
- Chaque pièce est retenue dès qu'elle passe dans ton inventaire, dans l'ordre que tu veux. La coche apparaît quand
  l'étape d'avant est faite.
- **Meilleures récompenses** pour ces quêtes : deux fois plus d'XP par pièce, et un tirage de butin en plus.
- Quelques tenues sont maintenant demandées en entier : pirate, chef cuisinier, scaphandre à trois boulons,
  abysse aveuglant, arcaniste, mage du feu.
- **Ta progression est conservée** : les pièces déjà validées le restent. Si tu avais déjà validé la première
  pièce d'un ensemble, la quête entière compte comme terminée. Les récompenses pas encore réclamées des
  autres pièces disparaissent : réclame-les avant la mise à jour.

### English

- **Armours and tools grouped**: a single quest for each full set of armour, and a single one for each set of
  tools (pickaxe, axe, shovel, hoe). Swords keep their own quest, like other weapons.
  163 quests replace 633, and the book goes from 6,396 to 5,926 quests.
- Each piece is remembered as soon as it enters your inventory, in any order. The tick shows once the step before
  is done.
- **Better rewards** for these quests: twice the XP per piece, plus one extra loot roll.
- A few outfits now ask for every piece: pirate, chef, three-bolt diving suit, Blinding Abyss, arcanist,
  pyromancer.
- **Your progress is kept**: pieces you already completed stay completed. If you had already completed the
  first piece of a set, the whole quest counts as done. Unclaimed rewards of the other pieces are lost: claim
  them before updating.

### Configs et scripts (17 fichiers)

<details><summary>Detail</summary>

- config/bcc-common.toml (modifie)
- config/ftbquests/quests/chapters/alexscaves.snbt (modifie)
- config/ftbquests/quests/chapters/armurerie.snbt (modifie)
- config/ftbquests/quests/chapters/ars_nouveau.snbt (modifie)
- config/ftbquests/quests/chapters/arsenal.snbt (modifie)
- config/ftbquests/quests/chapters/colonies.snbt (modifie)
- config/ftbquests/quests/chapters/crepuscule.snbt (modifie)
- config/ftbquests/quests/chapters/delices.snbt (modifie)
- config/ftbquests/quests/chapters/embers.snbt (modifie)
- config/ftbquests/quests/chapters/fin.snbt (modifie)
- config/ftbquests/quests/chapters/nether.snbt (modifie)
- config/ftbquests/quests/chapters/peches.snbt (modifie)
- config/ftbquests/quests/chapters/profondeurs.snbt (modifie)
- config/ftbquests/quests/chapters/reliques.snbt (modifie)
- config/ftbquests/quests/chapters/undergarden.snbt (modifie)
- kubejs/assets/eternalcraft/lang/en_us.json (modifie)
- kubejs/assets/eternalcraft/lang/fr_fr.json (modifie)

</details>

374 mods actifs.

## 0.10.0 (2026-12-12)

### Nouveautés

- **2 549 quêtes ajoutées** après avoir repassé tous les mods un par un : le livre compte maintenant 6 396 quêtes et
  71 chapitres, toujours en français et en anglais.
  - Boss et mini-boss : 62 (33 combats, avec leurs objets d'invocation et leurs trophées). Les boss de Terramity (Gob,
    le super renifleur, le gardien des épreuves, Merlin, Circé, Gundalf, la Vertu, l'ultra renifleur…), le gardien de
    Gaïa, la chimère sauvage, les créatures de Sons of Sins, les géants des grottes d'Alex, le ver du vide…
  - Magie : 811. Technique et énergie : 603. Cuisine : 301. Reliques, équipement et animaux : 291.
    Mondes à explorer : 284. Vie quotidienne : 105. Rangement : 92.
  - Trois nouveaux chapitres : « Les trouvailles d'Alex », « Reliques et curiosités » et « Les délices du monde ».
- **Aéronef steampunk** : les programmes `airship-pilot`, `airship-dashboard` et `airship-music` sont intégrés à tous les
  ordinateurs CC:Tweaked, en solo comme sur le serveur. Le plan Create `aeronef_steampunk_final.nbt` et le mode d'emploi
  (`schematics/aeronef_final_programs/README.txt`) sont installés chez tous les joueurs. Le pilote se commande aussi par
  le chat, près du vaisseau : `$airship help`.
- `airship-music` vient de [computercraft-streaming-music](https://github.com/terreng/computercraft-streaming-music) de
  Terren Gurule (licence MIT, fournie avec le programme). Il cherche et lit la musique par le service en ligne de ce projet.

### Corrections

- 18 quêtes impossibles retirées : les armures et outils en lapis et en acier de Mekanism Tools n'ont pas de recette dans le pack.
- L'argent brut et les plaques d'acier demandés sont maintenant ceux que l'on peut vraiment obtenir (Immersive Engineering).
- La table de désassemblage du Crépuscule, désactivée, est remplacée par le bocal à cigale.
- Les quêtes de Terramity expliquent comment invoquer chaque boss, dans l'ordre du mod.

### English

- **2,549 new quests** after going through every mod one by one: the book now holds 6,396 quests in 71 chapters, in
  French and English.
  - Bosses and mini-bosses: 62 (33 fights, plus summoning items and trophies). Terramity's bosses (Gob, the Super
    Sniffer, the Trial Guardian, Merlin, Circe, Gundalf, the Virtue, the Ultra Sniffer…), the Gaia Guardian, the Wilden
    Chimera, the Sons of Sins creatures, the Alex's Caves giants, the Void Worm…
  - Magic: 811. Tech and energy: 603. Cooking: 301. Relics, gear and animals: 291. Worlds to explore: 284.
    Daily life: 105. Storage: 92.
  - Three new chapters: Alex's finds, relics and curiosities, and the delights of the world.
- **Steampunk airship**: the `airship-pilot`, `airship-dashboard` and `airship-music` programs are built into every
  CC:Tweaked computer, in single player and on the server. The Create schematic `aeronef_steampunk_final.nbt` and its
  instructions (`schematics/aeronef_final_programs/README.txt`) are installed for every player. The pilot also takes chat
  commands near the ship: `$airship help`.
- `airship-music` comes from [computercraft-streaming-music](https://github.com/terreng/computercraft-streaming-music) by
  Terren Gurule (MIT licence, shipped with the program). It searches and streams music through that project's online service.
- Fixed: 18 impossible quests removed (Mekanism Tools lapis and steel gear has no recipe in this pack); raw silver and
  steel plates now ask for the obtainable versions; the disabled uncrafting table is replaced by the cicada jar;
  Terramity quests now explain how to summon each boss.

### Configs et scripts (53 fichiers)

<details><summary>Detail</summary>

- config/bcc-common.toml (modifie)
- config/ftbquests/quests/chapters/ae2.snbt (modifie)
- config/ftbquests/quests/chapters/aether.snbt (modifie)
- config/ftbquests/quests/chapters/airs.snbt (modifie)
- config/ftbquests/quests/chapters/alexscaves.snbt (modifie)
- config/ftbquests/quests/chapters/alexsmobs.snbt (ajoute)
- config/ftbquests/quests/chapters/armes.snbt (modifie)
- config/ftbquests/quests/chapters/armurerie.snbt (modifie)
- config/ftbquests/quests/chapters/ars_nouveau.snbt (modifie)
- config/ftbquests/quests/chapters/arsenal.snbt (modifie)
- config/ftbquests/quests/chapters/biomes.snbt (modifie)
- config/ftbquests/quests/chapters/boss.snbt (modifie)
- config/ftbquests/quests/chapters/botania.snbt (modifie)
- config/ftbquests/quests/chapters/colonies.snbt (modifie)
- config/ftbquests/quests/chapters/create_extras.snbt (modifie)
- config/ftbquests/quests/chapters/crepuscule.snbt (modifie)
- config/ftbquests/quests/chapters/delices.snbt (ajoute)
- config/ftbquests/quests/chapters/discotheque.snbt (modifie)
- config/ftbquests/quests/chapters/elevage.snbt (modifie)
- config/ftbquests/quests/chapters/embers.snbt (modifie)
- config/ftbquests/quests/chapters/enchantements.snbt (modifie)
- config/ftbquests/quests/chapters/energie.snbt (modifie)
- config/ftbquests/quests/chapters/engrenages.snbt (modifie)
- config/ftbquests/quests/chapters/equipement.snbt (modifie)
- config/ftbquests/quests/chapters/eternite.snbt (modifie)
- config/ftbquests/quests/chapters/etoiles.snbt (modifie)
- config/ftbquests/quests/chapters/fin.snbt (modifie)
- config/ftbquests/quests/chapters/forbidden.snbt (modifie)
- config/ftbquests/quests/chapters/hexerei.snbt (modifie)
- config/ftbquests/quests/chapters/immersive.snbt (modifie)
- config/ftbquests/quests/chapters/integrated.snbt (modifie)
- config/ftbquests/quests/chapters/malum.snbt (modifie)
- config/ftbquests/quests/chapters/mekanism.snbt (modifie)
- config/ftbquests/quests/chapters/nether.snbt (modifie)
- config/ftbquests/quests/chapters/ordinateurs.snbt (modifie)
- config/ftbquests/quests/chapters/pneumaticcraft.snbt (modifie)
- config/ftbquests/quests/chapters/qualite_vie.snbt (modifie)
- config/ftbquests/quests/chapters/reliques.snbt (ajoute)
- config/ftbquests/quests/chapters/stockage.snbt (modifie)
- config/ftbquests/quests/chapters/terramity.snbt (modifie)
- config/ftbquests/quests/chapters/undergarden.snbt (modifie)
- global_packs/required_data/eternal_airship/LICENSE-airship-music.txt (ajoute)
- global_packs/required_data/eternal_airship/data/computercraft/lua/rom/programs/airship-dashboard.lua (ajoute)
- global_packs/required_data/eternal_airship/data/computercraft/lua/rom/programs/airship-music.lua (ajoute)
- global_packs/required_data/eternal_airship/data/computercraft/lua/rom/programs/airship-pilot.lua (ajoute)
- global_packs/required_data/eternal_airship/pack.mcmeta (ajoute)
- kubejs/assets/eternalcraft/lang/en_us.json (modifie)
- kubejs/assets/eternalcraft/lang/fr_fr.json (modifie)
- schematics/aeronef_final_programs/README.txt (ajoute)
- schematics/aeronef_final_programs/dashboard/startup.lua (ajoute)
- schematics/aeronef_final_programs/music/startup.lua (ajoute)
- schematics/aeronef_final_programs/pilot/startup.lua (ajoute)
- schematics/aeronef_steampunk_final.nbt (ajoute)

</details>

374 mods actifs.

## 0.9.1 (2026-12-12)

### Corrections

- **Vaisseaux Valkyrien Skies** : les lits, les écrans d'ordinateur, les portes coulissantes de Create et les autres
  blocs animés posés sur un vaisseau ne sont plus invisibles. Embeddium Extras les croyait à des millions de blocs et
  ne les dessinait pas : son masquage selon la distance est désactivé, pour les blocs comme pour les créatures.
- Le plein écran passe en mode « sans bordure » par défaut (réglable dans les options graphiques).

### English

- **Valkyrien Skies ships**: beds, computer screens, Create sliding doors and other animated blocks on a ship are no
  longer invisible. Embeddium Extras' distance culling, which hid them, is now off for blocks and entities.
- Fullscreen now defaults to borderless mode (can be changed in the video settings).

Aucun changement de mods.

374 mods actifs.

## 0.9.0 (2026-12-11)

### Un vrai grand bestiaire

- **Nouveau groupe « L'Équinoxe : le grand bestiaire »** : 11 chapitres, 579 créatures et plus de 600 fiches,
  des monstres de la nuit aux créatures de légende, en passant par les eaux, les cavernes perdues, la Forêt du
  crépuscule, l'Aether, les planètes, l'Undergarden et les abeilles sauvages.
- Les monstres courants ont trois rangs (10, 50 puis 150 victoires), les autres une chasse plus courte.
  **Les animaux paisibles s'observent** : approche-toi et regarde-les, pas besoin de leur faire du mal.
- Chaque fiche indique la vie, l'attaque et ce que la créature laisse.
- À la fin de chaque section, un grand prix **au choix** t'attend quand 60 % des fiches sont terminées.
- L'ancien chapitre « Bestiaire » devient « Trésors de créatures », avec la même progression.

### Des récompenses qui servent vraiment

- **Plus aucune quête ne donne seulement de l'expérience.** Avant, c'était le cas d'environ 1 500 quêtes.
- Armes, armures et outils : caisses de forge par palier, avec de quoi fabriquer la panoplie suivante.
- Arbres : 16 rondins de l'arbre trouvé. Jardin, pêche, cuisine, ruches et musique : une caisse à leur thème.
- **Récompenses au choix** sur les grandes quêtes, et **sacs de butin** épiques pour les boss.
- Les quêtes déjà terminées gardent leur progression : leurs nouvelles récompenses peuvent être réclamées.

### Chapitres trop courts, complétés

- Biomes, Nether, Undergarden, Bumblezone, Otherside, End, Rails, Dans les airs, Ordinateurs, Péchés et jardins
  des morts, Armes à feu (tout le catalogue) et L'Éternité.
- Le livre passe de 57 chapitres et 2 814 quêtes à **68 chapitres et 3 865 quêtes**, en français et en anglais.

### Vos deux couleurs

- Le Soleil est maintenant **orangé doré** et la Lune **bleu violacé clair**. L'Équinoxe et l'Éternité passent de
  l'une à l'autre, lettre par lettre. Bannière, emblèmes, logo et boutons suivent les mêmes couleurs.
- **La peinture d'origine est de retour** : la boule bleue et orange (« green_bigger », et sa petite version
  « green »), telle qu'elle était dans le pack de départ.

### Démarrage et connexion

- **Le jeu démarre environ deux fois plus vite** : 4 min 15 dans les deux tests, contre 7 min 56 avant, sur le même
  PC. JEI se prépare en 1 min 25 à 1 min 30 au lieu de 2 min 11 à l'entrée dans un monde. Ces temps viennent d'une
  copie de test : sur une partie normale, le gain peut varier.
- Every Compat ne fabrique plus les variantes Rechiseled : elles n'avaient pas de modèle et écrivaient plus de
  250 000 lignes d'erreur à chaque lancement. Les blocs de Rechiseled eux-mêmes ne changent pas.
- JEI ne prépare plus les pages de recettes par « tag ». La recherche dans les info-bulles se fait maintenant
  avec le préfixe `#`.
- Sawmill ne trie plus ses recettes à la connexion du premier joueur (environ 4,5 secondes de blocage en moins).
- Le serveur attend 180 secondes au lieu de couper la connexion d'un joueur dont le PC charge lentement.

### Corrections

- Les boutons et la barre d'objets aux couleurs du pack s'affichent maintenant chez tout le monde, sans pack à cocher.
- Armes à feu : les carrés violets et noirs du chapitre sont remplacés par les vraies images.
- Better Days passe de 3.1.1.1 à 3.3.4.5.
- Dix fichiers de mods cassés sont réparés (succès, recettes, butin) : Aether Villages, Alex's Delight, Create
  Interactive, Enlightened End, Forbidden Arcanus, Nether's Delight, Nourished Nether, Terramity et les tags.

### English

- **A real Great Bestiary**: 11 new chapters, 579 creatures. Common monsters have three ranks, peaceful animals
  only need to be observed, and every section ends with a prize of your choice.
- **No quest gives only XP any more**: smith's crates, themed loot, choice rewards and loot bags. Quests you have
  already completed keep their progress, and their new rewards can be claimed.
- Short chapters were extended. The book now has 68 chapters and 3,865 quests.
- New colours: golden orange Sun, light purplish blue Moon, and a gradient of both for the Equinox and Eternity.
  The original blue and orange ball painting is back.
- About twice as fast to start in our tests (4 min 15 instead of 7 min 56), faster login, longer login timeout, Better Days updated, ten broken mod data files fixed.

### Mods mis a jour

- Better Days : betterdays-1.20.1-3.1.1.1-FORGE.jar -> 1.20.1-3.3.4.5-FORGE

374 mods actifs.

## 0.8.1 (2026-12-11)

### Livre de quêtes

- **Nouveau chapitre d'accueil, « Bienvenue »**, en tête du livre : une grande bannière Eternal Craft, puis
  quelques pages courtes : le pack en un coup d'œil, les trois voies (Équinoxe, Soleil, Lune), les touches
  utiles, jouer à plusieurs, les mises à jour et la page du projet.
- **Trois nouveaux chapitres dans « Le grand recueil »**, rangés par paliers comme les autres :
  - **Le potager** : toutes les cultures, du blé aux fruits des autres mondes (Farmer's Delight, Let's Do,
    Neapolitan, Atmospheric, Undergarden, Aether...).
  - **L'arboretum** : les 162 arbres de Productive Trees (fruitiers, noyers et épices, bois précieux, arbres
    étranges) et leurs fruits.
  - **Le rucher** : les outils de l'apiculteur et les rayons de toutes les abeilles de Productive Bees, des
    rayons sauvages aux métaux, aux machines et à la magie.
- Le livre passe à **57 chapitres et 2814 quêtes**, en français et en anglais. Les petits carrés de collection
  sont optionnels et se valident dès que l'objet est dans ton inventaire.
- Correction : la quête « Ne jamais se perdre » indiquait la mauvaise touche pour créer un point de passage
  (c'est + du pavé numérique, et U pour la liste).

Ta progression est conservée : aucune quête existante n'a changé d'identifiant.

### English

- New **Welcome** chapter at the top of the book: a large Eternal Craft banner, then short pages about the
  pack, the three paths, useful keys, playing together, updates and the project page.
- Three new chapters in **The Great Collection**: **The Vegetable Garden** (every crop), **The Arboretum**
  (all 162 Productive Trees trees and their fruits) and **The Apiary** (beekeeping tools and the combs of
  every Productive Bees bee). The book now has 57 chapters and 2814 quests. Progress is kept.

Aucun changement de mods ni de configs.

374 mods actifs.

## 0.8.0 (2026-12-11)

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

### Mods retires

- Snow Under Trees (v1.4.12)

### Configs et scripts (67 fichiers)

<details><summary>Detail</summary>

- config/bcc-common.toml (modifie)
- config/defaultoptions/options.txt (modifie)
- config/ftbquests/quests/chapter_groups.snbt (modifie)
- config/ftbquests/quests/chapters/abeilles.snbt (modifie)
- config/ftbquests/quests/chapters/ae2.snbt (modifie)
- config/ftbquests/quests/chapters/aether.snbt (modifie)
- config/ftbquests/quests/chapters/airs.snbt (modifie)
- config/ftbquests/quests/chapters/alexscaves.snbt (modifie)
- config/ftbquests/quests/chapters/aquarium.snbt (ajoute)
- config/ftbquests/quests/chapters/armes.snbt (modifie)
- config/ftbquests/quests/chapters/armurerie.snbt (ajoute)
- config/ftbquests/quests/chapters/ars_nouveau.snbt (modifie)
- config/ftbquests/quests/chapters/arsenal.snbt (ajoute)
- config/ftbquests/quests/chapters/bestiaire.snbt (modifie)
- config/ftbquests/quests/chapters/biomes.snbt (modifie)
- config/ftbquests/quests/chapters/boss.snbt (modifie)
- config/ftbquests/quests/chapters/botania.snbt (modifie)
- config/ftbquests/quests/chapters/bumblezone.snbt (modifie)
- config/ftbquests/quests/chapters/colonies.snbt (modifie)
- config/ftbquests/quests/chapters/create_extras.snbt (modifie)
- config/ftbquests/quests/chapters/crepuscule.snbt (modifie)
- config/ftbquests/quests/chapters/decoration.snbt (modifie)
- config/ftbquests/quests/chapters/discotheque.snbt (ajoute)
- config/ftbquests/quests/chapters/elevage.snbt (modifie)
- config/ftbquests/quests/chapters/embers.snbt (modifie)
- config/ftbquests/quests/chapters/enchantements.snbt (modifie)
- config/ftbquests/quests/chapters/energie.snbt (modifie)
- config/ftbquests/quests/chapters/engrenages.snbt (modifie)
- config/ftbquests/quests/chapters/equipement.snbt (modifie)
- config/ftbquests/quests/chapters/eternite.snbt (modifie)
- config/ftbquests/quests/chapters/etoiles.snbt (modifie)
- config/ftbquests/quests/chapters/exploration.snbt (modifie)
- config/ftbquests/quests/chapters/ferme_cuisine.snbt (modifie)
- config/ftbquests/quests/chapters/fin.snbt (modifie)
- config/ftbquests/quests/chapters/forbidden.snbt (modifie)
- config/ftbquests/quests/chapters/grande_table.snbt (ajoute)
- config/ftbquests/quests/chapters/herbier.snbt (ajoute)
- config/ftbquests/quests/chapters/hexerei.snbt (modifie)
- config/ftbquests/quests/chapters/immersive.snbt (modifie)
- config/ftbquests/quests/chapters/integrated.snbt (modifie)
- config/ftbquests/quests/chapters/malum.snbt (modifie)
- config/ftbquests/quests/chapters/mekanism.snbt (modifie)
- config/ftbquests/quests/chapters/nether.snbt (modifie)
- config/ftbquests/quests/chapters/ordinateurs.snbt (modifie)
- config/ftbquests/quests/chapters/peche.snbt (modifie)
- config/ftbquests/quests/chapters/peches.snbt (modifie)
- config/ftbquests/quests/chapters/pneumaticcraft.snbt (modifie)
- config/ftbquests/quests/chapters/premiers_pas.snbt (modifie)
- config/ftbquests/quests/chapters/profondeurs.snbt (modifie)
- config/ftbquests/quests/chapters/qualite_vie.snbt (modifie)
- config/ftbquests/quests/chapters/rails.snbt (modifie)
- config/ftbquests/quests/chapters/stockage.snbt (modifie)
- config/ftbquests/quests/chapters/terramity.snbt (modifie)
- config/ftbquests/quests/chapters/trophees.snbt (ajoute)
- config/ftbquests/quests/chapters/undergarden.snbt (modifie)
- config/ftbquests/quests/chapters/usines.snbt (modifie)
- config/simplebackups-common.toml (modifie)
- config/snowundertrees-common.toml (supprime)
- global_packs/required_resources/Eternal Craft Assets.zip (ajoute)
- global_packs/required_resources/Eternal Craft Paintings.zip (ajoute)
- global_packs/required_resources/Valhelsia Assets.zip (supprime)
- kubejs/assets/eternalcraft/lang/en_us.json (modifie)
- kubejs/assets/eternalcraft/lang/fr_fr.json (modifie)
- resourcepacks/Eternal Craft Paintings.zip (ajoute)
- resourcepacks/Eternal Craft UI.zip (ajoute)
- resourcepacks/Valhelsia Paintings.zip (supprime)
- resourcepacks/Valhelsia UI.zip (supprime)

</details>

374 mods actifs.

## 0.7.0 (2026-12-11)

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

### Configs et scripts (93 fichiers)

<details><summary>Detail</summary>

- config/bcc-common.toml (modifie)
- config/figura.json (modifie)
- config/fml.toml (modifie)
- config/ftbquests/quests/chapter_groups.snbt (modifie)
- config/ftbquests/quests/chapters/abeilles.snbt (ajoute)
- config/ftbquests/quests/chapters/ae2.snbt (modifie)
- config/ftbquests/quests/chapters/aether.snbt (ajoute)
- config/ftbquests/quests/chapters/airs.snbt (modifie)
- config/ftbquests/quests/chapters/alexscaves.snbt (ajoute)
- config/ftbquests/quests/chapters/armes.snbt (ajoute)
- config/ftbquests/quests/chapters/ars_nouveau.snbt (modifie)
- config/ftbquests/quests/chapters/bestiaire.snbt (ajoute)
- config/ftbquests/quests/chapters/biomes.snbt (ajoute)
- config/ftbquests/quests/chapters/boss.snbt (modifie)
- config/ftbquests/quests/chapters/botania.snbt (modifie)
- config/ftbquests/quests/chapters/bumblezone.snbt (ajoute)
- config/ftbquests/quests/chapters/colonies.snbt (modifie)
- config/ftbquests/quests/chapters/create_extras.snbt (ajoute)
- config/ftbquests/quests/chapters/crepuscule.snbt (ajoute)
- config/ftbquests/quests/chapters/decoration.snbt (ajoute)
- config/ftbquests/quests/chapters/elevage.snbt (ajoute)
- config/ftbquests/quests/chapters/embers.snbt (modifie)
- config/ftbquests/quests/chapters/enchantements.snbt (ajoute)
- config/ftbquests/quests/chapters/energie.snbt (modifie)
- config/ftbquests/quests/chapters/engrenages.snbt (modifie)
- config/ftbquests/quests/chapters/equipement.snbt (ajoute)
- config/ftbquests/quests/chapters/eternite.snbt (modifie)
- config/ftbquests/quests/chapters/etoiles.snbt (modifie)
- config/ftbquests/quests/chapters/exploration.snbt (modifie)
- config/ftbquests/quests/chapters/ferme_cuisine.snbt (modifie)
- config/ftbquests/quests/chapters/fin.snbt (ajoute)
- config/ftbquests/quests/chapters/forbidden.snbt (modifie)
- config/ftbquests/quests/chapters/hexerei.snbt (modifie)
- config/ftbquests/quests/chapters/immersive.snbt (modifie)
- config/ftbquests/quests/chapters/integrated.snbt (ajoute)
- config/ftbquests/quests/chapters/malum.snbt (modifie)
- config/ftbquests/quests/chapters/mekanism.snbt (modifie)
- config/ftbquests/quests/chapters/nether.snbt (ajoute)
- config/ftbquests/quests/chapters/ordinateurs.snbt (ajoute)
- config/ftbquests/quests/chapters/peche.snbt (ajoute)
- config/ftbquests/quests/chapters/peches.snbt (ajoute)
- config/ftbquests/quests/chapters/pneumaticcraft.snbt (modifie)
- config/ftbquests/quests/chapters/premiers_pas.snbt (modifie)
- config/ftbquests/quests/chapters/profondeurs.snbt (ajoute)
- config/ftbquests/quests/chapters/qualite_vie.snbt (ajoute)
- config/ftbquests/quests/chapters/rails.snbt (modifie)
- config/ftbquests/quests/chapters/stockage.snbt (modifie)
- config/ftbquests/quests/chapters/terramity.snbt (ajoute)
- config/ftbquests/quests/chapters/undergarden.snbt (ajoute)
- config/ftbquests/quests/chapters/usines.snbt (modifie)
- config/ftbquests/quests/data.snbt (modifie)
- config/ftbquests/quests/reward_tables/butin_equinoxe.snbt (modifie)
- config/ftbquests/quests/reward_tables/butin_equinoxe_epique.snbt (modifie)
- config/ftbquests/quests/reward_tables/butin_equinoxe_rare.snbt (modifie)
- config/ftbquests/quests/reward_tables/butin_lune.snbt (modifie)
- config/ftbquests/quests/reward_tables/butin_lune_epique.snbt (modifie)
- config/ftbquests/quests/reward_tables/butin_lune_rare.snbt (modifie)
- config/ftbquests/quests/reward_tables/butin_soleil.snbt (modifie)
- config/ftbquests/quests/reward_tables/butin_soleil_epique.snbt (modifie)
- config/ftbquests/quests/reward_tables/butin_soleil_rare.snbt (modifie)
- config/ftbquests/quests/reward_tables/tresor_eternite.snbt (modifie)
- kubejs/assets/eternalcraft/lang/en_us.json (ajoute)
- kubejs/assets/eternalcraft/lang/fr_fr.json (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_10.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_8.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/equinoxe_9.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_10.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_8.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/lune_9.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_1.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_10.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_2.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_3.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_4.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_5.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_6.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_7.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_8.png (ajoute)
- kubejs/assets/eternalcraft/textures/quests/soleil_9.png (ajoute)

</details>

375 mods actifs.

## 0.6.0 (2026-12-11)

### Performances

Version centrée sur la fluidité, côté serveur comme côté client. Rien n'est retiré du monde.

- **Serveur** : **ServerCore** ajoute une « portée d'activation » : les monstres et animaux loin des joueurs
  bougent moins souvent, et le serveur baisse tout seul la distance de simulation (jusqu'à 4) si ça rame.
  Les habitants MineColonies, les villageois, les gardes et les familiers d'Ars Nouveau ne sont jamais
  ralentis. Les contraptions Create et les vaisseaux restent actifs dans toute la distance de simulation.
  Une limite de reproduction empêche les élevages géants (32 animaux du même type dans 64 blocs).
- **AI Improvements** (IA des mobs plus légère) et **Async Locator** (les cartes au trésor et `/locate` ne
  figent plus le serveur).
- **Client** : **Entity Culling** (ne dessine plus ce qui est caché derrière les murs), **ImmediatelyFast**
  (interface, textes et cartes plus rapides) et **BadOptimizations**.
- **Snow Under Trees** n'ajoute plus de neige sous les arbres pendant les chutes de neige (il parcourait tous
  les chunks à chaque tick) ; la neige posée à la génération reste.
- Les mimics des campements d'Artifacts sont moins fréquents dans les nouveaux campements (35 % → 15 %).

Mesure sur une copie du monde (serveur dédié, sans joueur) : **27,5 ms → 17 ms par tick** (−37 %).

### Shaders

- **Complementary Reimagined** passe en r5.10.1 et devient le shader activé par défaut, avec un réglage
  équilibré : ombres courtes (96 blocs), reflets simples, anticrénelage FXAA. Mesuré à **50 FPS en moyenne**
  (60 max avec la synchro verticale) sur une GTX 1050 en distance de rendu 8.
- **MakeUp - Ultra Fast** est ajouté comme alternative légère si les FPS chutent. **Complementary Unbound**
  passe aussi en r5.10.1.
- Pour changer : Options → Vidéo → Packs de shaders (ou touche **O**). La touche **K** coupe/rallume les shaders.

### Réglages conseillés

- **Mémoire (Prism → Modifier l'instance → Paramètres → Java)** : 8 Go si tu joues sur le serveur du
  portable ; 9 Go si tu joues en solo sur le PC fixe (le jeu fait aussi tourner le monde). Ne monte pas au-delà
  avec 16 Go de RAM.
- **Arguments Java** (même écran, case « Arguments JVM ») :
  `-XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=130 -XX:+UnlockExperimentalVMOptions -XX:+DisableExplicitGC -XX:G1NewSizePercent=28 -XX:G1MaxNewSizePercent=40 -XX:G1HeapRegionSize=16M -XX:G1ReservePercent=20 -XX:G1MixedGCCountTarget=3 -XX:InitiatingHeapOccupancyPercent=15 -XX:G1MixedGCLiveThresholdPercent=90 -XX:SurvivorRatio=32 -XX:MaxTenuringThreshold=1 -XX:+PerfDisableSharedMem -XX:+UseStringDeduplication`
  (déjà inclus dans le zip client pour une nouvelle installation).
- **En jeu** : distance de rendu 8 avec les shaders (10-12 sans), distance de simulation 6, ombres des
  entités désactivées. Ce sont les valeurs par défaut d'une nouvelle installation.
- **Serveur** : le `user_jvm_args.txt` du zip serveur contient maintenant les flags d'Aikar (Java 17) ;
  garde `view-distance=8` et `simulation-distance=6`.

### Mods ajoutes

- AI Improvements (0.5.2)
- Async Locator (1.20-1.3.0)
- BadOptimizations (3.0.1)
- Entity Culling (1.12.3)
- ImmediatelyFast (1.5.5+1.20.4-forge)
- ServerCore (1.5.2+1.20.1)

375 mods actifs.

## 0.5.0 (2026-12-11)

### Mises à jour de mods (lot C)

Les grosses mises à jour qui attendaient d'être testées sur une copie du monde :

- **TaCZ** 1.2.0 (+ addon et Tweaks) : beaucoup de nouvelles armes et accessoires.
- **Create : Clockwork** 0.5.7 (+ Eureka 1.6.4 et le nouveau mod **Kelvin**, sorti du jar de Clockwork) :
  nouveaux blocs (gimbal bearing, moteur Stirling), propulseurs refaits, quelques recettes changées.
- **JEI** 15.75 (+ la nouvelle bibliothèque **MezzConfig**), et donc **Polymorph** 0.49.11.
- **Farmer's Delight** 1.3.4 (+ Twilight's Flavors & Delight) : nouveaux blocs et plats ; le panier devient
  panier en bambou / panier en bois.
- **Open Parties and Claims** 0.34, et donc **Xaero's Minimap** 26.6 et **World Map** 1.47 : les commandes
  s'appellent maintenant `/opac`, `/oclaims` et `/oparties`.
- **MineColonies** passe de la snapshot à la version stable 1318 (+ Structurize, BlockUI, Domum Ornamentum).
- **Sophisticated Backpacks / Storage** et leur bibliothèque, **Tetra**, **The Bumblezone**, **Aquamirae**,
  **FancyMenu**, **Integrated Dynamics** (et sa suite), **Raised**, **Joy of Painting**, **Music Maker**,
  **Goblin Traders**, **Simple Voice Chat**, **AllTheLeaks**, et d'autres (liste complète plus bas).
- **Sully's Mod** 3.3, **Every Compat** 2.9.30, **Critters and Companions** et **Right Click Harvest** :
  vérifiés sur la copie du monde, aucun de leurs blocs ou objets supprimés n'y était posé ou rangé.

### Gardé à son ancienne version

- **Galosphere** reste en 1.4.1 : la 1.5 supprime le baromètre, la balance en argent et le modèle
  d'amélioration en argent. Il y en a dans le monde (2 modèles rangés dans le réseau ME, une balance dans une
  structure) : ils auraient disparu.
- **Simple Discord RPC** et **CraterLib** restent en 4.0.1 / 2.1.4 : leurs nouvelles versions font planter le
  jeu au démarrage.

### Réglages

- Every Compat 2.9.30 ajoute un module pour Rechiseled qui crée environ 8 500 nouveaux blocs (variantes
  ciselées de chaque bois) : le jeu manquait de mémoire au chargement. Ce module est désactivé ; ces blocs
  n'existaient pas avant, rien ne disparaît.
- La configuration de JEI passe au nouveau format (dossier `config/jei/client`) ; les anciens réglages du pack
  sont repris.

### Corrigé

- Les recettes du compresseur d'Ad Astra ajoutées par le pack (plaques à partir de lingots) ne se chargeaient
  pas : elles fonctionnent maintenant.
- Polissage du jade de Sully's Mod (meule et papier de verre) adapté au nouveau nom du jade.

Testé sur une copie du monde du serveur (serveur dédié) et en client. Le livre de quêtes est inchangé :
tous ses objets existent toujours.

### Mods ajoutes

- Kelvin (1.20.1-0.5.2-forge)
- MezzConfig (0.7.3)

### Mods mis a jour

- [TaCZ] Timeless and Classics Zero Guns : tacz-1.20.1-1.1.8-hotfix.jar -> 1.2.0-hotfix
- AEInfinityBooster : AEInfinityBooster v1.20.1-1.0.0+51 -> aeinfinitybooster-forge-2.1.2-mc1.20.1
- AllTheLeaks (Memory Leak Fix) : alltheleaks-0.1.3-beta+1.20.1-forge.jar -> alltheleaks-1.1.6-1.20.1-forge
- Almanac Lib : almanac-1.20.x-forge-1.0.2.jar -> 1.26.11.1
- Aquamirae [Forge Edition] : Aquamirae 6.0.0 -> 6.4.0
- BlockUI : blockui-1.20.1-1.0.190-snapshot.jar -> blockui-1.20.1-1.0.193
- Chunk Sending : chunksending-1.20.1-2.8.jar -> chunksending-1.20.1-4.1
- Clockwork : 1.20.1-forge-0.5.6 -> 1.20.1-forge-0.5.7.2
- Create: Dragons Plus : Create: Dragons Plus 1.11.7 for Create 1.20.1-6.0.8 -> 1.11.9
- Create: Enchantment Industry : Create: Enchantment Industry 2.5.2 for Create 6.0.8-291 -> 2.5.4b
- Critters and Companions : [Forge] Critters and Companions 2.7.0 -> 2.7.2
- Cyclops Core : CyclopsCore-1.20.1-1.19.10.jar -> CyclopsCore-1.20.1-1.22.5
- Domum Ornamentum : domum_ornamentum-1.20.1-1.0.303-snapshot-universal.jar -> domum_ornamentum-1.20.1-1.0.304-snapshot-universal
- Every Compat (Wood Good) : 1.20-2.9.24-forge -> 1.20-2.9.30-forge
- FancyMenu : [Forge] v3.5.0 MC 1.20.1 -> 3.11.2-1.20.1-forge
- Farmer's Delight : Farmer's Delight 1.2.7 - 1.20.1 -> 1.20.1-1.3.4
- Farsight [Forge/Neo] : farsight-1.20.1-3.7.jar -> farsight-1.20.1-5.8
- Framework : Framework 0.7.15 -> framework-forge-1.20.1-0.8.0
- Global Packs : Global Packs - Forge - 1.19.4 - v1.16.2 -> globalpacks-forge-1.20.1-19.3.7
- Goblin Traders : Goblin Traders 1.9.3 -> goblintraders-forge-1.20.1-1.11.5
- Integrated Crafting : IntegratedCrafting-1.20.1-1.1.11.jar -> IntegratedCrafting-1.20.1-1.4.11
- Integrated Dynamics : IntegratedDynamics-1.20.1-1.25.6.jar -> IntegratedDynamics-1.20.1-1.31.5
- Integrated Terminals : IntegratedTerminals-1.20.1-1.6.6.jar -> IntegratedTerminals-1.20.1-1.7.2
- Integrated Tunnels : IntegratedTunnels-1.20.1-1.8.36.jar -> IntegratedTunnels-1.20.1-1.10.1
- Joy of Painting : Forge 1.20.1 - Version 1.0.1 -> 1.20.1-2.0.0
- Just Enough Items (JEI) : 15.20.0.106 for Forge 1.20.1 -> 15.75.0.244
- KubeJS Create : KubeJS Create Forge 2001.2.5-build.2 -> 2001.3.0-build.8+forge
- Let Me Despawn : letmedespawn-1.20.x-forge-1.5.0.jar -> 1.26.11.1
- MineColonies : minecolonies-1.20.1-1.1.1278-snapshot.jar -> minecolonies-1.20.1-1.1.1318
- Music Maker : Forge 1.20.1 - Version 1.0.2 -> 1.20.1-1.2.0
- mutil : mutil-1.20.1-6.2.0.jar -> 6.3.0
- Obscure API [Forge Edition] : Obscure API 15 -> 18
- Open Parties and Claims : b0.24.0 for Forge 1.20(.1) -> forge-1.20.1-0.34.1
- Polymorph (Fabric/Forge/Quilt) : 0.49.9+1.20.1 -> 0.49.11+1.20.1
- Raised : Raised 4.0.1 (Forge 1.20.1) -> Forge-1.20.1-6.0.3
- RightClickHarvest : V4.5.3+1.20.1 (Forge 1.20.1) -> 4.7.2+1.20.1
- Serene Seasons Plus : Forge-1.20.1-5.1.2 -> Forge-Version-sereneseasonsplus-1.20.1-5.2.4.1
- Simple Voice Chat : [FORGE][1.20.1] Simple Voice Chat 1.20.1-2.6.22 -> voicechat-forge-1.20.1-2.6.27
- Sophisticated Backpacks : sophisticatedbackpacks-1.20.1-3.24.67.2109.jar -> sophisticatedbackpacks-1.20.1-3.26.26.2283
- Sophisticated Backpacks Create Integration : sophisticatedbackpackscreateintegration-1.20.1-0.1.9.151.jar -> sophisticatedbackpackscreateintegration-1.20.1-0.1.13.193
- Sophisticated Core : sophisticatedcore-1.20.1-1.3.83.2295.jar -> sophisticatedcore-1.20.1-1.5.47.2523
- Sophisticated Storage : sophisticatedstorage-1.20.1-1.4.85.2124.jar -> sophisticatedstorage-1.20.1-1.5.28.2262
- Sophisticated Storage Create Integration : sophisticatedstoragecreateintegration-1.20.1-0.1.24.221.jar -> sophisticatedstoragecreateintegration-1.20.1-0.1.29.261
- Structurize : structurize-1.20.1-1.0.818.jar -> structurize-1.20.1-1.0.826
- Sullys Mod : 3.2.1-beta -> 3.3.1-beta
- TaCZ addon : taczaddon-1.1.8.1-hotfix5-forge-1.20.1.jar -> 1.2.0
- TaCZ Tweaks : TaCZ Tweaks 2.14.2 for TaCZ 1.1.8 -> 2.15.0
- Tetra : tetra-1.20.1-6.9.0.jar -> 6.17.0
- tetracelium : tetracelium-1.20.1-1.3.1.jar -> 1.3.2
- Tetranomicon : Tetranomicon 1.6.1 - 1.20.1 -> tetranomicon-1.6.2-1.20.1
- The Bumblezone (NeoForge/Forge) : The Bumblezone v7.13.4 (1.20.1 MC Forge) -> 7.20.1+1.20.1-forge
- Twilight's Flavors & Delight : twilightdelight-2.0.13.jar -> twilightdelight-2.2.10
- VS Eureka Mod : [Forge 1.20.1] v1.6.3 -> 1.20.1-forge-1.6.4
- Xaero's Minimap : 25.2.0_Forge_1.20 -> forge-1.20.1-26.6.0
- Xaero's World Map : 1.39.4_Forge_1.20 -> forge-1.20.1-1.47.0

369 mods actifs.

## 0.4.0 (2026-12-09)

### Le livre de quêtes

Eternal Craft a maintenant son livre de quêtes (FTB Quests) : **23 chapitres, 288 quêtes**, tous en français.
Il s'ouvre avec le bouton en forme de livre, en haut à gauche de l'inventaire.

- **L'Équinoxe** (pour tout le monde) : Premiers pas (JEI, carte, claims, chat vocal, équipes), Ferme et cuisine,
  Rangement, Colonies, Exploration, Les grands ennemis et le chapitre final L'Éternité.
- **Voie du Soleil** (technologie) : Create (bases, usines, trains, navires volants), Mekanism, Applied Energistics 2,
  Immersive Engineering, PneumaticCraft, Powah et Extreme Reactors, Ad Astra.
- **Voie de la Lune** (magie) : Ars Nouveau, Botania, Malum, Forbidden & Arcanus, Embers, Hexerei.
- Rien n'est obligatoire : la progression est libre, les objets demandés ne sont jamais consommés.
- Récompenses : de l'XP et un tirage dans le coffre de la voie (Soleil, Lune ou Équinoxe), du commun à l'épique
  selon l'importance de la quête ; les grands accomplissements donnent le Trésor de l'Éternité.
- **Jouer à plusieurs** : pour partager la progression des quêtes avec tes amis, crée une équipe avec
  `/ftbteams party create <nom>` puis invite-les avec `/ftbteams party invite <joueur>`.

Testé sur une copie du monde du serveur (serveur dédié) et en client.

### Mods ajoutes

- FTB Library (Forge) (ftb-library-forge-2001.2.13)
- FTB Quests (Forge) (ftb-quests-forge-2001.4.22)
- FTB Teams (Forge) (ftb-teams-forge-2001.3.2)
- FTB XMod Compat (ftb-xmod-compat-forge-2.1.3)
- Item Filters (item-filters-forge-2001.1.0-build.59)

367 mods actifs.

## 0.3.1 (2026-12-07)

### Mises a jour de mods (lot B)

- 57 mods mis a jour vers leur derniere version 1.20.1 Forge : corrections et petites ameliorations sans risque
  pour les mondes existants (Botania, Malum, Embers, KubeJS, Patchouli, Waystones, Storage Drawers, Balm,
  CC: Tweaked...).
- Gardes a leur version actuelle pour l'instant :
  - Galosphere, Sully's Mod et Every Compat : leurs nouvelles versions suppriment des blocs et objets
    (barometre, ancre distordue et bombe d'argent de Galosphere, ambre de Sully's Mod, certains coffres et haies
    d'Every Compat). Ceux poses dans le monde disparaitraient.
  - Polymorph : sa nouvelle version demande une version de JEI plus recente (JEI fait partie du lot C).
  - Xaero's Minimap et Xaero's World Map : leurs nouvelles versions demandent Open Parties and Claims 0.32.4
    ou plus (lot C).
  - Critters and Companions et Right Click Harvest : leur nouvelle version demande une dependance de plus.
- Teste sur une copie du monde du serveur (serveur dedie) et en client.

### Mods mis a jour

- Abnormals Delight : Abnormals Delight 1.20.1 - 5.0.0 -> 5.0.1
- Animal Pens : animal_pen-forge-1.20-2.4.3 -> 2.5.2-1.20+Forge
- Apocalypse Now : inventoryessentials-forge-1.20.1-8.2.18.jar -> inventoryessentials-forge-1.20.1-8.2.19
- Applied Energistics 2 Wireless Terminals : ae2wtlib-15.2.3-forge.jar -> 15.3.3-forge
- Aquaculture 2 : Aquaculture-1.20.1-2.5.5.jar -> Aquaculture-1.20.1-2.5.7
- Bagus Lib : bagus_lib-1.20.1-5.3.0.jar -> 1.20.1-5.6.1
- Balm : balm-forge-1.20.1-7.3.42.jar -> balm-forge-1.20.1-7.3.44
- Better Advancements : BetterAdvancements-Forge-1.20.1-0.4.2.10.jar -> 0.6.0.73
- Bookshelf : Bookshelf-Forge-1.20.1-20.2.13.jar -> 20.2.15
- Botania : Botania-1.20.1-448-FORGE.jar -> 1.20.1-456-forge
- Chat Heads : [Forge 1.20.1] 0.13.17 -> 0.15.7
- Clickable advancements : clickadv-1.20.1-3.8.jar -> clickadv-1.20.1-3.9
- Common Capabilities : CommonCapabilities-1.20.1-2.9.4.jar -> CommonCapabilities-1.20.1-2.9.11
- Crafting Tweaks : craftingtweaks-forge-1.20.1-18.2.5.jar -> craftingtweaks-forge-1.20.1-18.2.9
- Dark Utilities : DarkUtilities-Forge-1.20.1-17.0.5.jar -> 17.0.6
- Default Options : defaultoptions-forge-1.20-18.0.1.jar -> defaultoptions-forge-1.20.1-18.0.5
- Dynamic FPS : v3.9.3 -> 3.11.4
- Embers Rekindled : embersrekindled-1.20.1-1.4.0.jar -> 1.20.1-1.4.7
- Enchantment Descriptions : EnchantmentDescriptions-Forge-1.20.1-17.1.19.jar -> 17.1.21
- FastSuite : FastSuite-1.20.1-5.1.0.jar -> FastSuite-1.20.1-5.1.2
- Fusion (Connected Textures) : fusion-1.3.12-forge-mc1.20.1.jar -> 1.3.17-forge-mc1.20.1
- Guard Villagers : guardvillagers-1.20.1-1.6.10.jar -> 1.6.20
- Hunter'sReturn : hunters_return-1.20.1-11.7.0.jar -> 1.20.1-11.8.0
- Inventory Sorter : inventorysorter-1.20.1-23.0.8.jar -> inventorysorter-1.20.1-23.0.11
- Jade Addons (Neo/Forge) : [Forge 1.20.1] 5.3.1 -> 5.5.1+forge
- Jade 🔍 : [Forge 1.20.1] 11.13.1 -> 11.13.3+forge
- JamLib : V1.3.5+1.20.1 (Forge 1.20.1) -> jamlib-forge-1.3.6+1.20.1-patch.1
- Kiwi 🥝 (Neo/Forge) : [Forge 1.20.1] 11.8.30 -> 11.10.3+forge
- KleeSlabs : kleeslabs-forge-1.20.1-15.0.6.jar -> kleeslabs-forge-1.20.1-15.0.12
- KubeJS : KubeJS Forge 2001.6.5-build.16 -> 2001.6.5-build.26+forge
- LootJS: KubeJS Addon : LootJS-Forge-1.20.1-2.12.0 -> 1.20.1-2.13.1+forge
- Macaw's Bridges : v3.0.0 / mc1.20.1 - Forge -> 3.1.2
- Macaw's Trapdoors : v1.1.4 / mc1.20.1 - Forge -> 1.1.5
- Malum : malum-1.20.1-1.6.6.jar -> 1.20.1-1.6.7
- MonoLib : forge-1.20.1-4.1.0 -> forge-1.20.1-4.1.2
- Nature's Compass : NaturesCompass-1.20.1-1.11.2-forge.jar -> 1.20.1-1.12.0-forge
- Not Enough Animations : 1.9.3-1.20.1 - Forge -> 1.12.7
- OpenBlocks Elevator : elevatorid-1.20.1-lex-1.9.jar -> elevatorid-1.20.1-1.9.2-forge
- Patchouli : Patchouli-1.20.1-84.1-FORGE.jar -> 1.20.1-85-forge
- Pig Pen Cipher : PigPen-Forge-1.20.1-15.0.2.jar -> 15.0.3
- Plushie Buddies : plushie_buddies-1.0.1-1.20.1.jar -> 1.0.2-1.20.1
- project-1378402 : Barnyard Computers 1.jar -> 1.122.0
- Rechiseled : rechiseled-1.2.5-forge-mc1.20.1.jar -> 1.2.6-forge-mc1.20.1
- Runelic : Runelic-Forge-1.20.1-18.0.2.jar -> 18.0.4
- Sawmill : sawmill-1.20-1.4.6.jar -> 1.20-1.4.11
- Server Performance - Smooth Chunk Save : smoothchunk-1.20.1-4.1.jar -> smoothchunk-1.20.1-4.4
- Snow! Real Magic! ⛄ (Neo/Forge) : [Forge 1.20.1] 10.6.1 -> 10.7.0
- Sons Of Sins : sons-of-sins-1.20.1-2.1.11.jar -> 2.2.1
- Storage Drawers : Storage Drawers-1.20.1-forge-12.14.3 -> StorageDrawers-forge-1.20.1-12.15.1
- SuperMartijn642's Core Lib : supermartijn642corelib-1.1.24a-forge-mc1.20.1.jar -> 1.1.27-forge-mc1.20.1
- Tips : Tips-Forge-1.20.1-12.1.8.jar -> 12.1.9
- Tool Stats : ToolStats-Forge-1.20.1-16.0.9.jar -> 16.0.10
- TrashSlot : trashslot-forge-1.20-15.1.2.jar -> trashslot-forge-1.20.1-15.1.5
- Visuality: Reforged : Visuality: Reforged 2.0.2 for 1.20-1.20.1 -> 2.2.0
- Walkers : 1.20.1-forge-5.8.12 -> walkers-5.8.13
- Waystones : waystones-forge-1.20.1-14.1.20.jar -> waystones-forge-1.20.1-14.1.21
- Zeta : Zeta-1.0-30.jar -> 1.20.1-1.0-31

362 mods actifs.

## 0.3.0 (2026-12-07)

### Mods mis a jour

- Ad Astra : [Forge] Ad Astra 1.15.20 -> 1.15.21
- Applied Botanics Addon : 1.5.0 [FORGE] -> 1.5.2-forge
- Applied Energistics 2 : AE2 15.4.10 [FORGE] -> 15.4.12
- Applied Mekanistics : 1.4.2 -> 1.4.3
- Ars Elemental : Ars_Elemental 1.20.1-0.6.7.8 -> ars_elemental-1.20.1-0.6.8.0
- Ars Nouveau : ars_nouveau-1.20.1-4.12.6-all.jar -> 4.12.7
- Artifacts : artifacts-forge-9.5.16.jar -> 9.5.20
- Blueprint : Blueprint 1.20.1 - 7.1.3 -> 7.1.5
- Chalk : Chalk - 1.20.1 - 1.6.5 -> 1.6.7
- Citadel : citadel-2.6.1-1.20.1 -> 2.6.3
- CodeChicken Lib 1.8.+ : CodeChicken Lib 1.20.1-4.4.0.516 -> 4.4.0.528
- CraftedCore : 1.20.1-forge-5.8.2 -> 1.20.1-forge-5.8.3
- Create: Copycats+ : copycats-3.0.7+mc.1.20.1-forge -> 3.0.10+mc.1.20.1-forge
- Create: Steam 'n' Rails : Steam 'n' Rails 1.7.2 Forge 1.20.1 C6 -> 1.7.4+forge-mc1.20.1
- CreativeCore : CreativeCore_FORGE_v2.12.32_mc1.20.1.jar -> 2.12.42
- ExtendedAE : ExtendedAE-1.20-1.4.19-forge.jar -> ExtendedAE-1.20-1.4.22-forge
- Gardens of the Dead : gardens-of-the-dead-forge-4.0.1.jar -> 4.0.4
- GeckoLib : geckolib-forge-1.20.1-4.7.1.2.jar -> 4.8.6
- Mekanism : Mekanism-1.20.1-10.4.15.75.jar -> 10.4.16.80
- Mekanism Additions : MekanismAdditions-1.20.1-10.4.15.75.jar -> 10.4.16.80
- Mekanism Generators : MekanismGenerators-1.20.1-10.4.15.75.jar -> 10.4.16.80
- Mekanism Tools : MekanismTools-1.20.1-10.4.15.75.jar -> 10.4.16.80
- ModernFix : modernfix-forge-5.21.0+mc1.20.1.jar -> 5.28.9+mc1.20.1
- Moonlight Lib : moonlight-1.20-2.16.34-forge.jar -> 1.20-2.16.39-forge
- Mowzie's Mobs : Mowzie's Mobs - 1.7.1 -> 1.8.2
- PneumaticCraft: Repressurized : pneumaticcraft-repressurized-6.0.20+mc1.20.1.jar -> 6.0.23
- Ribbits : Ribbits [Forge] 3.0.4 for 1.20.1 -> 3.0.5
- Savage & Ravage : Savage & Ravage 1.20.1 - 6.0.0 -> 6.0.1
- Simple Backups : SimpleBackups-1.20.1-3.1.8.jar -> 1.20.1-3.1.19
- Snow Under Trees : snowundertrees-1.20.1-1.4.10.jar -> v1.4.12
- Supplementaries : supplementaries-1.20-3.1.43-forge.jar -> 1.20-3.1.45-forge
- YUNG's Cave Biomes (Forge/NeoForge) : [1.20.1] YUNG's Cave Biomes v2.0.4 (Forge) -> 1.20.1-Forge-2.0.5

362 mods actifs.

## 0.2.2 (2026-12-07)

### Menus et identite du pack

- Le serveur **Eternal Craft** (82.66.213.1) apparait automatiquement dans la liste Multijoueur. Le fichier n'est
  installe que s'il n'existe pas encore : les serveurs que tu as ajoutes toi-meme ne sont jamais effaces.
- Retire la publicite BisectHosting : le mod BHMenu (banniere « Need a server? » et bouton vert « Public Servers »
  de l'ecran Multijoueur) et le bouton carre « Rent a Server » du menu principal.
- Menu principal : le bouton Multijoueur a maintenant la meme largeur que Solo.
- Nouveau logo Eternal Craft a la place du logo Valhelsia 6 (genere par `tools/logo.py`).
- Titre de la fenetre : « Eternal Craft ». Better Compatibility Checker affiche aussi Eternal Craft et la version du pack.

### Correctif

- Create: Extra Copycats revient en 1.0.1 (la 1.0.2 fait planter le serveur dedie). La 1.0.1 n'a pas le bloc
  « Copycat Collapsible Grid » (aucun n'etait pose dans les mondes verifies) ; les autres blocs sont identiques.

### Mods retires

- BisectHosting Server Integration Menu [FORGE] (BH Menu 1.20.1 V2.4.2)

### Mods mis a jour

- Create: Extra Copycats : 1.0.2 -> 1.0.1 (retour en arriere, desormais telecharge depuis Modrinth)

### Configs et scripts (6 fichiers)

<details><summary>Detail</summary>

- config/bcc-common.toml (modifie)
- config/bhmenu-client.toml (supprime)
- config/fancymenu/assets/eternal_craft_logo.png (ajoute)
- config/fancymenu/config.txt (modifie)
- config/fancymenu/customization/valhelsia-main_menu.txt (modifie)
- config/fancymenu/options.txt (modifie)

</details>

362 mods actifs.

## 0.2.1 (2026-12-07)

### Reglages

- Mega Torch (Torchmaster) : bloque aussi les gnomes (Gnome, Royal Gnome) et les fees (bleue, verte, rose) de Terramity,
  qui attaquaient les villageois MineColonies. Ajoutes aussi a la Dread Lamp.
- Torchmaster : verification de spawn agressive activee, pour que la Mega Torch l'emporte sur les autres mods.

### Correctif

- Zip client : la commande de pre-lancement (mise a jour packwiz) etait mal ecrite dans `instance.cfg`
  (Prism lisait `$INST_JAVA-jar ...`) et echouait au lancement. Si tu as importe le zip 0.2.0, reimporte
  `EternalCraft-client-0.2.1.zip`, ou dans Prism > Modifier > Parametres > Commandes personnalisees, mets en pre-lancement :
  `"$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/Kyolomnstr/eternal-craft/main/pack/pack.toml`

## 0.2.0 (2026-12-07)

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

### Mods ajoutes

- Figura
- Panic Figura (Add-on For Figura Mod)
- Productive Trees

### Mods retires

- [TaCZ] ChaosCraft's Apocalyptic Arsernal (ChaosCraft's Apocalyptic Arsernal v.1.0.1)
- [TACZ] LesRaisins Tactical Equipements
- AmbientSounds 6
- Controllable (Controllable 0.21.7)
- Ender Storage 1.8.+ (EnderStorage 1.20.1-2.11.0.188-universal)
- Essential_1-4-1-1_forge_1-20-1
- Little Logistics ([Forge/NeoForged] 1.20.1.2)
- Minecolonies: ColonyWeb
- Refined Storage (v1.12.4)
- Refined Storage Addons (v0.10.0)
- Tough As Nails (Tough As Nails Forge 1.20.1-9.2.0.171)

### Configs et scripts (8 fichiers)

<details><summary>Detail</summary>

- config/colonyweb-common.toml (supprime)
- config/everycomp-hazardous.toml (modifie)
- config/fabric/indigo-renderer.properties (modifie)
- config/oculus.properties (modifie)
- config/toughasnails/client.toml (supprime)
- config/toughasnails/temperature.toml (supprime)
- config/toughasnails/thirst.toml (supprime)
- config/xaerominimap_entities.json (modifie)

</details>

363 mods actifs.

## 0.1.0 (2026-12-06)

Version initiale d'Eternal Craft, basee sur Valhelsia 6 (6.2.3) avec les ajouts deja faits.

- Minecraft 1.20.1, Forge 47.4.10
- 371 mods actifs

<details><summary>Liste complete des mods</summary>

- [Let's Do] API  (API - 1.2.15 - FORGE - 1.20.1)
- [Let's Do] Bakery - Farm&Charm Compat (Bakery - 2.0.6 - FORGE - 1.20.1)
- [Let's Do] Brewery - Farm&Charm Compat ( Brewery - 2.0.6 - FORGE - 1.20.1)
- [Let's Do] Candlelight - Farm&Charm Compat (Candlelight - 2.0.5 - FORGE - 1.20.1)
- [Let's Do] Farm & Charm (Farm&Charm - 1.0.14 - FORGE - 1.20.1)
- [Let's Do] HerbalBrews (HerbalBrews - 1.0.12 - FORGE - 1.20.1)
- [Let's Do] Meadow (Meadow- 1.3.25 - FORGE - 1.20.1 )
- [Let's Do] Vinery (Vinery - 1.4.41 - FORGE - 1.20.1)
- [TaCZ] ChaosCraft's Apocalyptic Arsernal (ChaosCraft's Apocalyptic Arsernal v.1.0.1)
- [TACZ] Gucci & Vuitton Attachments
- [TACZ] LesRaisins Tactical Equipements
- [TaCZ] Timeless and Classics Zero Guns
- Abnormals Delight (Abnormals Delight 1.20.1 - 5.0.0)
- Ad Astra ([Forge] Ad Astra 1.15.20)
- Advanced Peripherals
- Advancement Frames
- Advancement Plaques [Neo/Forge]
- AE2 MEGA Things ([1.20.1] v1.0.8)
- AE2 Things [Forge] (AE2 Things v1.2.1)
- AE2: Crafting Tree
- AEInfinityBooster (AEInfinityBooster v1.20.1-1.0.0+51)
- Aether No Nerf
- Aether Villages ([FORGE] AetherVillages-1.20.1-1.0.7-forge.jar)
- Aether: Lost Content Addon (Lost Aether Content 1.20.1-v1.2.3)
- Alex's Caves (alexscaves-2.0.2)
- Alex's Delight
- Alex's Mobs (alexsmobs-1.22.9)
- AllTheLeaks (Memory Leak Fix)
- Allurement (Allurement 1.20.1 - 4.0.0)
- Almanac Lib
- Ambient Environment
- AmbientSounds 6
- Amendments
- Animal Pens (animal_pen-forge-1.20-2.4.3)
- Apocalypse Now
- Apotheosis
- Apothic Attributes
- Apothic Curios
- AppleSkin
- Applied Botanics Addon (1.5.0 [FORGE])
- Applied Energistics 2 (AE2 15.4.10 [FORGE])
- Applied Energistics 2 Wireless Terminals
- Applied Mekanistics (1.4.2)
- Aquaculture 2
- Aquamirae [Forge Edition] (Aquamirae 6.0.0)
- Architectury API ([Forge 1.20(.1)] v9.2.14)
- Ars Creo
- Ars Elemental (Ars_Elemental 1.20.1-0.6.7.8)
- Ars Nouveau
- Ars Énergistique (1.2.0 ([Neo]Forge 1.20.1))
- Artifacts
- Ash API ([Forge 1.20.1] v3.0.2)
- Atmospheric (Atmospheric 1.20.1 - 6.1.1)
- Autumnity (Autumnity 1.20.1 - 5.0.2)
- Bad Wither No Cookie - Reloaded
- Bagus Lib
- Balm
- Berry Good (Berry Good 1.20.1 - 7.0.0)
- Better Advancements
- Better Compatibility Checker (BetterCompatibilityChecker Forge 4.0.8+mc1.20.1)
- Better Days
- Better Jukeboxes
- Better Lily Pads
- Better Ping Display
- BetterF3 (BetterF3 Forge v7.0.2 (1.20/1.20.1))
- Biomes O' Plenty (Biomes O' Plenty Forge 1.20.1-19.0.0.96)
- BisectHosting Server Integration Menu [FORGE] (BH Menu 1.20.1 V2.4.2)
- BlockUI
- Blueprint (Blueprint 1.20.1 - 7.1.3)
- Boatload (Boatload 1.20.1 - 5.0.1)
- Bookshelf
- Botania
- Botarium ([Forge/NeoForge] Botarium 2.3.4)
- Buzzier Bees (Buzzier Bees 1.20.1 - 6.0.1)
- Caelus API
- Carpeted Stairs & Slabs
- Carry On (carryon-forge-1.20.1-2.1.2.7)
- Catalogue (Catalogue 1.8.0)
- CC: Eureka (1.1.1)
- CC: VS (0.6.6)
- Chalk (Chalk - 1.20.1 - 1.6.5)
- Charm of Undying (Fabric/Forge/Quilt)
- Chat Heads ([Forge 1.20.1] 0.13.17)
- Cherished Worlds
- Chimes (Chimes-v2.1.1-1.20.1-Forge)
- Chunk Sending
- Chunky (Forge/NeoForge) (Chunky 1.3.146)
- Citadel (citadel-2.6.1-1.20.1)
- Clayworks (Clayworks 1.20.1 - 3.0.4)
- Clean Tooltips
- Clear Despawn [Forge]
- Clickable advancements
- Clockwork (1.20.1-forge-0.5.6)
- Cloth Config API (Fabric/Forge/NeoForge) ([Forge 1.20(.1)] v11.1.136)
- Clumps
- CodeChicken Lib 1.8.+ (CodeChicken Lib 1.20.1-4.4.0.516)
- Comforts
- Common Capabilities
- Configured (Configured 2.2.3)
- Connectivity
- Controllable (Controllable 0.21.7)
- Controlling
- Cosmetic Armor Reworked
- CraftedCore (1.20.1-forge-5.8.2)
- Crafting Tweaks
- CraterLib ([Forge 1.20/1.20.1] CraterLib - 2.1.4)
- Create (Create 6.0.8 for mc1.20.1)
- Create Big Cannons (Create Big Cannons v5.11.4 for Forge 1.20.1, Create v6.0.7+)
- Create Crafts & Additions (createaddition-forge-1.20.1-1.3.3)
- Create Slice & Dice (Forge 3.6.0)
- Create Slime Craft (Create Slime Craft Forge 1.20.1 BetaV1.4)
- Create: Copycats+ (copycats-3.0.7+mc.1.20.1-forge)
- Create: Create O' Plenty (Create + Biomes O' Plenty Mod compat)
- Create: Dragons Plus (Create: Dragons Plus 1.11.7 for Create 1.20.1-6.0.8)
- Create: Enchantment Industry (Create: Enchantment Industry 2.5.2 for Create 6.0.8-291)
- Create: Ender Transmission (1.20.1 v2.1.1)
- Create: Extra Copycats
- Create: Extra Gauges (Extra Gauges 2.0.7 [1.20.1])
- Create: Interactive (1.2.1)
- Create: Radars
- Create: Steam 'n' Rails (Steam 'n' Rails 1.7.2 Forge 1.20.1 C6)
- Create: Valkyrien Logistics (Create: Valkyrien Logistics - Forge - 1.1.2)
- CreativeCore
- Creeper Overhaul ([Forge] Creeperoverhaul 3.0.2)
- Critters and Companions ([Forge] Critters and Companions 2.7.0)
- Cupboard
- Curios API
- Cyclops Core
- Dark Utilities
- Deep Aether
- Deeper and Darker (v1.3.3 for Forge 1.20.1)
- Default Options
- Dis-Enchanting Table ([Forge/Fabric] Dis-Enchanting Table - MC 1.20.1 - 5.0.2)
- Domum Ornamentum
- Drawers Tooltip (1.20.1-forge-8.0.0)
- Dusk
- Dynamic FPS (v3.9.3)
- Dynamic View and Simulation Distances
- Eccentric Tome
- Ecologics (Ecologics 2.2.0 (Forge 1.20.1))
- Elytra Slot
- Embeddium ([1.20.1] Embeddium 0.3.31)
- Embers Rekindled
- Enchantment Descriptions
- Ender Storage 1.8.+ (EnderStorage 1.20.1-2.11.0.188-universal)
- Enderman Overhaul ([Forge] Enderman Overhaul 1.0.4)
- Enlightend (5.0.14)
- Essential_1-4-1-1_forge_1-20-1
- Etched (3.0.4)
- Every Compat (Wood Good) (everycomp-1.20-2.9.24-forge)
- ExtendedAE
- Extreme Reactors
- Fairy Lights (fairylights-7.0.0-1.20.1)
- Falling Leaves (NeoForge/Forge) (FallingLeaves-(Forge)-1.20.1-2.1.2)
- FallingTree (1.20.1-4.3.4)
- FancyMenu ([Forge] v3.5.0 MC 1.20.1)
- Farmer's Delight (Farmer's Delight 1.2.7 - 1.20.1)
- Farsight [Forge/Neo]
- Farsighted Mobs (Forge & NeoForge)
- FastSuite
- FerriteCore ((Neo)Forge)
- fix GPU memory leak
- Flower Patch
- Flux Networks (Flux-Networks-1.20.1-7.2.1)
- Forbidden and Arcanus
- Forge CIT
- FramedBlocks
- Framework (Framework 0.7.15)
- fusion-1.3.12-forge-mc1.20.1
- Gabou's Libs (Forge-1.8.1)
- Galosphere (Galosphere 1.20.1 - 1.4.1 - FORGE)
- Gardens of the Dead
- GeckoLib
- GlitchCore (GlitchCore Forge 1.20.1-0.0.1.1)
- Global Packs (Global Packs - Forge - 1.19.4 - v1.16.2)
- Glodium
- Goblin Traders (Goblin Traders 1.9.3)
- GravityVS (1.0.2)
- Guard Villagers
- GuideME (GuideME 20.1.15)
- Happy Pride Moth! ([Forge 1.20] Happy Pride Moth!)
- Haunted Harvest
- Hearth & Home (Hearth & Home 2.0.3 (Forge 1.20.1))
- Hexerei (1.20.1-0.4.2.3)
- Hunter'sReturn
- Iceberg [Neo/Forge]
- Immersive Engineering (ImmersiveEngineering-1.20.1-10.2.0-183)
- Incubation (Incubation 1.20.1 - 4.0.4)
- Integrated Crafting
- Integrated Dynamics
- Integrated Terminals
- Integrated Tunnels
- Inventory HUD+ ([Forge][1.20.1]InventoryHud(v3.4.26))
- Inventory Sorter
- Iris & Oculus Flywheel Compat (Forge 1.20.1+2.0.3-beta)
- Jade Addons (Neo/Forge) ([Forge 1.20.1] 5.3.1)
- Jade VS (1.3.0)
- Jade 🔍 ([Forge 1.20.1] 11.13.1)
- JamLib (V1.3.5+1.20.1 (Forge 1.20.1))
- Joy of Painting (Forge 1.20.1 - Version 1.0.1)
- Just Enough Items (JEI) (15.20.0.106 for Forge 1.20.1)
- Kiwi 🥝 (Neo/Forge) ([Forge 1.20.1] 11.8.30)
- KleeSlabs
- Konkrete ([Forge] v1.8.0 MC 1.20-1.20.1)
- Kotlin for Forge (Kotlin for Forge 4.12.0)
- Krypton Reforged
- KubeJS (KubeJS Forge 2001.6.5-build.16)
- KubeJS Ars Nouveau
- KubeJS Botania
- KubeJS Create (KubeJS Create Forge 2001.2.5-build.2)
- KubeJS Delight (kubejsdelight-1.20.1-1.1.2.jar)
- Let Me Despawn
- Light Overlay (Rift/Forge/Fabric) ([Forge 1.20 - 1.20.1] v8.0.0)
- Little Logistics ([Forge/NeoForged] 1.20.1.2)
- Lodestone
- Loot Integrations
- LootJS: KubeJS Addon (LootJS-Forge-1.20.1-2.12.0)
- Lootr (Forge & NeoForge)
- Macaw's Bridges (v3.0.0 / mc1.20.1 - Forge)
- Macaw's Trapdoors (v1.1.4 / mc1.20.1 - Forge)
- Malum
- MEGA Cells (2.4.6 (Forge 1.20.1))
- Mekanism
- Mekanism Additions
- Mekanism Generators
- Mekanism Tools
- Melody ([Forge] v1.0.3 MC 1.20.1-1.20.4)
- MineColonies
- Minecolonies: ColonyWeb
- MmmMmmMmmmmm
- ModernFix
- MonoLib (forge-1.20.1-4.1.0)
- Moonlight Lib
- Mouse Tweaks ([1.20.1 Forge] Mouse Tweaks 2.25.1)
- Mowzie's Mobs (Mowzie's Mobs - 1.7.1)
- MrCrayfish's Furniture Mod: Refurbished (MrCrayfish's Furniture Mod: Refurbished 1.0.20)
- Multi-Piston
- Music Maker (Forge 1.20.1 - Version 1.0.2)
- mutil
- Nature's Compass
- Neapolitan (Neapolitan 1.20.1 - 5.1.0)
- Neat
- Nether's Delight (1.20.1-4.0)
- Netherific (0.2.5 - 1.20.1)
- NetherPortalFix
- Not Enough Animations (1.9.3-1.20.1 - Forge)
- Obscure API [Forge Edition] (Obscure API 15)
- Ocean's Delight (oceansdelight-1.0.2-1.20)
- Oculus (Oculus mc1.20.1-1.8.0)
- Open Parties and Claims (b0.24.0 for Forge 1.20(.1))
- OpenBlocks Elevator
- Paintings ++
- Panoramica [Forge] ([Forge] v1.2.1 MC 1.19-1.20.1)
- Patchouli
- Personality (Personality 1.20.1 - 4.1.0)
- Pig Pen Cipher
- Placebo
- Plushie Buddies
- PneumaticCraft: Repressurized
- Polymorph (Fabric/Forge/Quilt)
- Polymorphic Energistics (0.1.1 (Forge 1.20.1))
- Powah! (Rearchitected) ([FORGE 1.20.1] v5.0.11)
- Productive Bees
- project-1378402 (Barnyard Computers 1.jar)
- Quark
- Quark Oddities
- Raised (Raised 4.0.1 (Forge 1.20.1))
- rechiseled-1.2.5-forge-mc1.20.1
- Rechiseled: Create (1.1.1-forge-mc1.20)
- Recipe Essentials
- Refined Storage (v1.12.4)
- Refined Storage Addons (v0.10.0)
- ReMorphed | Identity-style Morphing, Rebuilt (1.20.1-forge-4.2)
- Resourceful Config ([Forge] Resourceful Config 2.1.3)
- Resourceful Lib ([Forge] Resourceful Lib 2.1.29)
- Rhino (Rhino Forge 2001.2.3-build.10)
- Ribbits (Ribbits [Forge] 3.0.4 for 1.20.1)
- RightClickHarvest (V4.5.3+1.20.1 (Forge 1.20.1))
- Ritchie's Projectile Library (Ritchie's Projectile Library v2.1.1 for Forge 1.20.1)
- Runelic
- Savage & Ravage (Savage & Ravage 1.20.1 - 6.0.0)
- Sawmill
- Searchables
- Serene & Slice Compat (0.3.3 For Forge 1.20.1)
- Serene Seasons (Serene Seasons Forge 1.20.1-9.1.0.3)
- Serene Seasons Plus (Forge-1.20.1-5.1.2)
- Server Performance - Smooth Chunk Save
- ServerConfig Updater
- Simple Backups
- Simple Discord RPC ([1.18.2 - 1.21.5] Simple RPC Universal 4.0.1)
- Simple Voice Chat ([FORGE][1.20.1] Simple Voice Chat 1.20.1-2.6.22)
- SkinShifter (1.20.1-forge-1.3)
- Slime Delight
- Snow Under Trees
- Snow! Real Magic! ⛄ (Neo/Forge) ([Forge 1.20.1] 10.6.1)
- Sodium/Embeddium Extras (SodiumExtras Forge 1.0.7 for 1.20.1)
- Sodium/Embeddium Options API (SodiumOptionsAPI Forge 1.0.10 for 1.20.1)
- Sons Of Sins
- Sophisticated Backpacks
- Sophisticated Backpacks Create Integration
- Sophisticated Backpacks Etched Integration (1.20.1-1.0.0)
- Sophisticated Core
- Sophisticated Storage
- Sophisticated Storage Create Integration
- spark (1.10.53 (Forge 1.20.1))
- Storage Drawers (Storage Drawers-1.20.1-forge-12.14.3)
- Storage Labels
- Storage Racks (Storage Racks 1.20.1 1.9)
- Structure Essentials
- Structure Gel API (Structure Gel 1.20.1-v2.16.2)
- Structurize
- Sullys Mod (sullysmod-3.2.1-beta)
- SuperMartijn642's Config Lib (SuperMartijn642's Config Library 1.1.8 for Forge 1.20)
- supermartijn642corelib-1.1.24a-forge-mc1.20.1
- Supplementaries
- Supplementaries Squared
- TaCZ addon
- TaCZ Ammo Query
- TaCZ Tweaks (TaCZ Tweaks 2.14.2 for TaCZ 1.1.8)
- TerraBlender (Forge) (TerraBlender Forge 1.20.1-3.0.1.10)
- Terramity
- Tetra
- tetracelium
- Tetranomicon (Tetranomicon 1.6.1 - 1.20.1)
- The Aether (The Aether - 1.20.1-1.5.2-neoforge)
- The Bumblezone (NeoForge/Forge) (The Bumblezone v7.13.4 (1.20.1 MC Forge))
- The Conjurer (The Conjurer 1.20.1-v1.1.6)
- The Endergetic Expansion (Endergetic 1.20.1 - 5.0.1)
- The Twilight Forest (Twilight Forest - MC 1.20.1 - 4.3.2508)
- The Undergarden (The Undergarden 0.8.14)
- Tips
- Toast Control
- Too Fast
- Tool Stats
- Torchmaster (torchmaster-20.1.9)
- Tough As Nails (Tough As Nails Forge 1.20.1-9.2.0.171)
- TownTalk (TownTalk 1.20 1.1.0)
- Transparent ([Forge 1.20.1] v8.0.1)
- TrashSlot
- Twigs ([1.20.1]Twigs v3.1.1-forge)
- Twilight's Flavors & Delight
- Upgrade Aquatic (Upgrade Aquatic 1.20.1 - 6.0.3)
- Valhelsia Core ([Forge] Valhelsia Core - 1.1.2)
- Valhelsia Furniture ([Forge] Valhelsia Furniture - 1.1.3)
- Valhelsia Structures ([Forge] Valhelsia Structures - 1.1.2)
- Valhelsia Tweaks ([Forge] Valhelsia Tweaks - 0.1.0)
- Valkyrien Skies (Forge/Fabric) ([Forge 1.20.1] v2.4.11)
- VeinMiner (1.1.0+mod)
- Vertical Slabs Compat
- Visuality: Reforged (Visuality: Reforged 2.0.2 for 1.20-1.20.1)
- VS ChunkLoader
- VS Eureka Mod ([Forge 1.20.1] v1.6.3)
- VS Safe and Sound (1.1.1)
- VS: Ship Retrieval Service (1.1.0)
- Walkers (1.20.1-forge-5.8.12)
- Waystones
- Woodworks (Woodworks 1.20.1 - 3.0.2)
- Xaero's Minimap (v25.2.0 for Forge 1.20(.1))
- Xaero's World Map (1.39.4 for Forge 1.20(.1))
- YetAnotherConfigLib (3.6.6 for forge 1.20.1)
- YUNG's API (Forge/NeoForge) ([1.20] YUNG's API v4.0.6 (Forge))
- YUNG's Better Desert Temples (Forge/NeoForge) ([1.20] YUNG's Better Desert Temples v3.0.3 (Forge))
- YUNG's Better Dungeons (Forge/NeoForge) ([1.20] YUNG's Better Dungeons v4.0.4 (Forge))
- YUNG's Better End Island (Forge/NeoForge) ([1.20] YUNG's Better End Island v2.0.6 (Forge))
- YUNG's Better Jungle Temples (Forge/NeoForge) ([1.20] YUNG's Better Jungle Temples v2.0.5 (Forge))
- YUNG's Better Nether Fortresses (Forge/NeoForge) ([1.20] YUNG's Better Nether Fortresses v2.0.6 (Forge))
- YUNG's Better Ocean Monuments (Forge/NeoForge) ([1.20] YUNG's Better Ocean Monuments v3.0.4 (Forge))
- YUNG's Better Strongholds (Forge/NeoForge) ([1.20] YUNG's Better Strongholds v4.0.3 (Forge))
- YUNG's Cave Biomes (Forge/NeoForge) ([1.20.1] YUNG's Cave Biomes v2.0.4 (Forge))
- ZeroCore 2
- Zeta

</details>

