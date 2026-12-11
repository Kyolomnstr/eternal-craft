"""La Voie de la Lune : magie, esprits et mysteres. Voir quetes.py pour l'API."""
from quetes_eq_complements import plus
from quetes_lu_magie import ars_nouveau, botania, malum, forbidden, embers, hexerei
from quetes_lu_mysteres import terramity, enchantements, peches
from quetes_lu_extras import ars_plus, botania_plus, malum_plus, hexerei_plus, enchant_plus
from quetes_so_plus import _peches

CHAPITRES = [plus(ars_nouveau, ars_plus), plus(botania, botania_plus), plus(malum, malum_plus), forbidden, embers,
             plus(hexerei, hexerei_plus), terramity, plus(enchantements, enchant_plus), plus(peches, _peches)]
