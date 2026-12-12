"""La Voie de la Lune : magie, esprits et mysteres. Voir quetes.py pour l'API."""
from quetes_eq_complements import plus
from quetes_lu_magie import ars_nouveau, botania, malum, forbidden, embers, hexerei
from quetes_lu_mysteres import terramity, enchantements, peches
from quetes_lu_extras import ars_plus, botania_plus, malum_plus, hexerei_plus, enchant_plus
from quetes_so_plus import _peches

import quetes_audit as Q

CHAPITRES = [plus(plus(ars_nouveau, ars_plus), Q._ars3), plus(plus(botania, botania_plus), Q._botania2), plus(plus(malum, malum_plus), Q._malum2),
             plus(forbidden, Q._forbidden), plus(embers, Q._embers2),
             plus(plus(hexerei, hexerei_plus), Q._hexerei3), plus(terramity, Q._terramity),
             plus(plus(enchantements, enchant_plus), Q._enchant3), plus(peches, _peches)]
