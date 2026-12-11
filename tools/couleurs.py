"""Les deux couleurs d'Eternal Craft, au meme endroit pour les quetes, la banniere et le theme.

Soleil : orange jaunatre. Lune : bleu violace leger. L'Equinoxe et l'Eternite : la fusion des deux,
en degrade, comme un ciel de crepuscule (peche, rose pale, lilas).
"""
from __future__ import annotations

SOLEIL = [(255, 226, 138), (255, 176, 46), (238, 138, 22), (132, 66, 10)]   # clair, franc, soutenu, ombre
LUNE = [(214, 216, 255), (146, 150, 255), (98, 98, 214), (34, 32, 88)]
NUIT = (18, 15, 46)
LISERE = (255, 240, 205)

SOL_HEX = "#{:02X}{:02X}{:02X}".format(*SOLEIL[1])
LUNE_HEX = "#{:02X}{:02X}{:02X}".format(*LUNE[1])


def _oklab(c):
    r, g, b = ((x / 255) / 12.92 if x <= 10 else ((x / 255 + 0.055) / 1.055) ** 2.4 for x in c)
    l, m, s = ((0.4122 * r + 0.5363 * g + 0.0515 * b) ** (1 / 3), (0.2119 * r + 0.6807 * g + 0.1074 * b) ** (1 / 3),
               (0.0883 * r + 0.2817 * g + 0.6300 * b) ** (1 / 3))
    return (0.2105 * l + 0.7936 * m - 0.0041 * s, 1.9780 * l - 2.4286 * m + 0.4506 * s, 0.0259 * l + 0.7828 * m - 0.8087 * s)


def _rgb(lab):
    L, a, b = lab
    l, m, s = (L + 0.3963 * a + 0.2158 * b) ** 3, (L - 0.1056 * a - 0.0639 * b) ** 3, (L - 0.0895 * a - 1.2915 * b) ** 3
    lin = (4.0767 * l - 3.3077 * m + 0.2310 * s, -1.2684 * l + 2.6098 * m - 0.3413 * s, -0.0042 * l - 0.7034 * m + 1.7076 * s)
    return tuple(int(round(255 * max(0.0, min(1.0, 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055)))) for x in lin)


def fusion(t: float, a=SOLEIL[1], b=LUNE[1]) -> tuple[int, int, int]:
    """Couleur du degrade soleil -> lune (t de 0 a 1). Melange en espace OKLab, avec un voile de rose
    au milieu : peche, rose pale, lilas, sans gris terne ni rouge vif."""
    t = max(0.0, min(1.0, t))
    la, lb = _oklab(a), _oklab(b)
    lab = [la[i] + (lb[i] - la[i]) * t for i in range(3)]
    k = 4 * t * (1 - t)
    lab[0] += 0.02 * k
    lab[1] += 0.06 * k
    return _rgb(lab)


def degrade(texte: str) -> str:
    """Colore un texte lettre par lettre pour FTB Quests (&#RRGGBB)."""
    lettres = [c for c in texte if not c.isspace()]
    n, out = 0, []
    for c in texte:
        if c.isspace():
            out.append(c)
            continue
        t = n / max(1, len(lettres) - 1)
        n += 1
        out.append("&#{:02X}{:02X}{:02X}".format(*fusion(t)) + ("\\&" if c == "&" else c))
    return "".join(out)
