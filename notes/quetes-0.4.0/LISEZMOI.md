# Quetes 0.4.0 (preparees, pas encore dans le pack)

- `tools/quetes.py` genere les quetes ; `quests/` est le resultat (contenu de `minecraft/config/ftbquests/quests`).
- `mods.json` : FTB Quests 2001.4.22, FTB Library 2001.2.13, FTB Teams 2001.3.2, Item Filters 2001.1.0-build.59,
  FTB XMod Compat 2.1.3 (1.20.1 Forge, cote client et serveur).
- Teste le 2026-12-07 sur un serveur dedie de test (copie du monde) : FTB Quests charge 4 groupes, 17 chapitres,
  49 quetes, 3 tables de butin, sans erreur.

Pour appliquer :

    python tools/eternal.py update notes/quetes-0.4.0/mods.json
    python tools/quetes.py minecraft/config/ftbquests/quests ids.txt
    python tools/eternal.py pack 0.4.0  (puis notes, starters, tests, release)
