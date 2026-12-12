"""La Voie du Soleil : machines, technologie, energie et etoiles. Voir quetes.py pour l'API."""
from quetes_so_create import engrenages, usines, create_extras, rails, airs
from quetes_so_industrie import mekanism, immersive, pneumaticcraft, etoiles
from quetes_so_reseaux import energie, ae2, integrated, ordinateurs
from quetes_eq_complements import plus
from quetes_so_plus import _airs, _ordinateurs, _rails

import quetes_audit as Q

CHAPITRES = [plus(engrenages, Q._create), usines, plus(create_extras, Q._create_extras), plus(rails, _rails),
             plus(plus(airs, _airs), Q._airs2), plus(mekanism, Q._mekanism), plus(immersive, Q._immersive),
             plus(pneumaticcraft, Q._pneumatic), plus(etoiles, Q._etoiles), plus(energie, Q._energie), plus(ae2, Q._ae2),
             plus(integrated, Q._reseaux), plus(plus(ordinateurs, _ordinateurs), Q._ordinateurs2)]
