# Quetes 0.4.0 (publiees dans Eternal Craft 0.4.0)

- `tools/quetes.py` genere les quetes ; `quests/` est le resultat (contenu de `minecraft/config/ftbquests/quests`).
- `mods.json` : FTB Quests 2001.4.22, FTB Library 2001.2.13, FTB Teams 2001.3.2, Item Filters 2001.1.0-build.59,
  FTB XMod Compat 2.1.3 (1.20.1 Forge, cote client et serveur).
- 23 chapitres, 288 quetes, 10 tables de butin. Teste le 2026-12-09 : serveur dedie sur une copie du monde et client
  (menu principal), sans erreur.

Pour regenerer apres une modification de tools/quetes.py ou tools/quetes_contenu.py :

    python tools/quetes.py minecraft/config/ftbquests/quests ids.txt ents.txt
    python tools/eternal.py pack <version>  (puis notes, starters, tests, release)
