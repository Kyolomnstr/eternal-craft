"""La Voie du Soleil : machines, technologie, energie et etoiles. Voir quetes.py pour l'API."""
from quetes_so_create import engrenages, usines, create_extras, rails, airs
from quetes_so_industrie import mekanism, immersive, pneumaticcraft, etoiles
from quetes_so_reseaux import energie, ae2, integrated, ordinateurs
from quetes_eq_complements import plus
from quetes_so_plus import _airs, _ordinateurs, _rails

CHAPITRES = [engrenages, usines, create_extras, plus(rails, _rails), plus(airs, _airs), mekanism, immersive, pneumaticcraft, etoiles,
             energie, ae2, integrated, plus(ordinateurs, _ordinateurs)]
