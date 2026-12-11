"""Theme visuel Eternal Craft (0.8.0) : remplace les packs Valhelsia (UI, Assets, Paintings).

    python tools/theme.py <widgets.png de Minecraft 1.20.1>

Ecrit :
  minecraft/resourcepacks/Eternal Craft UI.zip          boutons et barre d'objets aux couleurs de l'equinoxe
                                                        (recoloration des zones de widgets.png du jeu)
  minecraft/resourcepacks/Eternal Craft Paintings.zip   peintures originales, memes noms et memes tailles que
                                                        celles de l'ancien pack (les tableaux poses restent valides)
  (ces deux packs sont aussi copies dans minecraft/global_packs/required_resources, qui les active toujours)
  minecraft/global_packs/required_resources/Eternal Craft Assets.zip
                                                        noms d'aliments du jeu (meme role que l'ancien pack) + icone
Les images des peintures sont dessinees ici, a partir de formes simples, sauf « green » et « green_bigger »
(le soleil et la lune), remises telles quelles dans la 0.9.0 : voir tools/peintures/CREDITS.txt.
"""
from __future__ import annotations

import io
import json
import math
import random
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
MC = ROOT / "minecraft"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from couleurs import LISERE, LUNE, NUIT, SOLEIL  # noqa: E402

PAINTINGS = [  # nom, largeur, hauteur (pixels, 16 par bloc) : identiques a l'ancien pack
    ("arch_illager", 16, 32), ("dog", 32, 32), ("panda", 32, 32), ("pig", 16, 16), ("portal", 32, 32),
    ("trail", 32, 32), ("bee", 32, 16), ("creeper_face", 16, 16), ("duck", 32, 32), ("feesh", 16, 32),
    ("frog", 32, 32), ("parrot", 16, 16), ("puffer", 16, 16), ("sunflower", 16, 32), ("cogsworth", 32, 32),
    ("green", 32, 32), ("green_bigger", 48, 32), ("tractor", 32, 32),
]


# ------------------------------------------------------------------ outils de dessin
def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(stops, t):
    t = max(0.0, min(1.0, t))
    n = len(stops) - 1
    i = min(int(t * n), n - 1)
    return lerp(stops[i], stops[i + 1], t * n - i)


def sky(im, top, bottom):
    w, h = im.size
    px = im.load()
    for y in range(h):
        c = lerp(top, bottom, y / max(1, h - 1))
        for x in range(w):
            px[x, y] = c + (255,)


def stars(im, rnd, n, limit=1.0):
    w, h = im.size
    px = im.load()
    for _ in range(n):
        x, y = rnd.randrange(w), rnd.randrange(max(1, int(h * limit)))
        px[x, y] = (255, 250, 220, 255) if rnd.random() < 0.7 else (190, 210, 255, 255)


def disc(dr, cx, cy, r, col):
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)


def hills(im, rnd, base, amp, col, freq=None):
    w, h = im.size
    dr = ImageDraw.Draw(im)
    freq = freq or rnd.uniform(0.15, 0.35)
    ph = rnd.uniform(0, 6.3)
    for x in range(w):
        top = int(base + amp * math.sin(x * freq + ph) + amp * 0.5 * math.sin(x * freq * 2.3 + ph * 1.7))
        dr.line((x, top, x, h), fill=col)


def frame(im, col):
    w, h = im.size
    dr = ImageDraw.Draw(im)
    dr.rectangle((0, 0, w - 1, h - 1), outline=col)


# ------------------------------------------------------------------ scenes
def scene_sun(im, rnd):
    w, h = im.size
    sky(im, (255, 196, 110), (250, 120, 60))
    dr = ImageDraw.Draw(im)
    disc(dr, w * rnd.uniform(0.3, 0.7), h * 0.45, min(w, h) * 0.2, SOLEIL[0])
    hills(im, rnd, h * 0.65, h * 0.06, SOLEIL[3])
    hills(im, rnd, h * 0.8, h * 0.05, (70, 34, 18))


def scene_moon(im, rnd):
    w, h = im.size
    sky(im, NUIT, LUNE[2])
    stars(im, rnd, w * h // 40, 0.7)
    dr = ImageDraw.Draw(im)
    cx, cy, r = w * rnd.uniform(0.3, 0.7), h * 0.35, min(w, h) * 0.18
    disc(dr, cx, cy, r, LUNE[0])
    disc(dr, cx + r * 0.45, cy - r * 0.2, r * 0.85, lerp(NUIT, LUNE[2], 0.35))
    hills(im, rnd, h * 0.75, h * 0.05, LUNE[3])


def scene_equinox(im, rnd):
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            t = y / max(1, h - 1)
            px[x, y] = (lerp(SOLEIL[1], SOLEIL[3], t) if x < w / 2 else lerp(LUNE[2], NUIT, t)) + (255,)
    stars(im, rnd, w * h // 60)
    dr = ImageDraw.Draw(im)
    cx, cy, r = w / 2, h / 2, min(w, h) * 0.3
    dr.pieslice((cx - r, cy - r, cx + r, cy + r), 90, 270, fill=SOLEIL[0])
    dr.pieslice((cx - r, cy - r, cx + r, cy + r), 270, 90, fill=LUNE[0])
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=LISERE)


def scene_sea(im, rnd):
    w, h = im.size
    sky(im, (90, 140, 230), (250, 190, 130))
    dr = ImageDraw.Draw(im)
    disc(dr, w * 0.5, h * 0.55, min(w, h) * 0.16, SOLEIL[0])
    sea = int(h * 0.58)
    for y in range(sea, h):
        t = (y - sea) / max(1, h - sea)
        dr.line((0, y, w, y), fill=lerp(LUNE[1], LUNE[3], t))
    for _ in range(w * h // 50):
        x, y = rnd.randrange(w), rnd.randrange(sea, h)
        dr.point((x, y), fill=SOLEIL[0])


def scene_forest(im, rnd):
    w, h = im.size
    sky(im, (120, 170, 220), (220, 230, 200))
    hills(im, rnd, h * 0.6, h * 0.05, (70, 120, 70))
    dr = ImageDraw.Draw(im)
    for _ in range(max(3, w // 4)):
        x = rnd.randrange(w)
        base = rnd.randrange(int(h * 0.65), h)
        th = rnd.randrange(h // 4, h // 2)
        dr.line((x, base, x, base - th // 3), fill=(80, 50, 30))
        dr.polygon([(x - 3, base - th // 3), (x + 3, base - th // 3), (x, base - th)],
                   fill=rnd.choice([(30, 90, 50), (40, 110, 60), (25, 75, 45)]))


def scene_mountain(im, rnd):
    w, h = im.size
    sky(im, LUNE[1], (200, 220, 255))
    dr = ImageDraw.Draw(im)
    for k in range(3):
        peak = rnd.uniform(0.2, 0.8) * w
        top = h * (0.25 + 0.12 * k)
        col = lerp((90, 100, 140), (40, 50, 80), k / 2)
        dr.polygon([(peak - w * 0.6, h), (peak, top), (peak + w * 0.6, h)], fill=col)
        dr.polygon([(peak - 3, top + 3), (peak, top), (peak + 3, top + 3)], fill=(240, 245, 255))


def scene_aurora(im, rnd):
    w, h = im.size
    sky(im, NUIT, (20, 40, 70))
    stars(im, rnd, w * h // 30)
    px = im.load()
    ph = rnd.uniform(0, 6)
    for x in range(w):
        y0 = int(h * 0.3 + h * 0.12 * math.sin(x * 0.25 + ph))
        for d in range(int(h * 0.25)):
            y = y0 + d
            if 0 <= y < h:
                a = 1 - d / (h * 0.25)
                px[x, y] = lerp(px[x, y][:3], (90, 240, 170) if x % 7 else (150, 120, 250), a * 0.8) + (255,)
    hills(im, rnd, h * 0.82, h * 0.04, (8, 10, 20))


def scene_tower(im, rnd):
    w, h = im.size
    sky(im, (60, 40, 90), SOLEIL[1])
    dr = ImageDraw.Draw(im)
    hills(im, rnd, h * 0.78, h * 0.03, (40, 25, 40))
    tx, tw = w // 2, max(3, w // 6)
    dr.rectangle((tx - tw, int(h * 0.3), tx + tw, h), fill=(35, 22, 40))
    dr.polygon([(tx - tw - 2, int(h * 0.3)), (tx + tw + 2, int(h * 0.3)), (tx, int(h * 0.12))], fill=(55, 30, 50))
    dr.point((tx, int(h * 0.45)), fill=SOLEIL[0])


def scene_flowers(im, rnd):
    w, h = im.size
    sky(im, (140, 200, 250), (210, 240, 255))
    hills(im, rnd, h * 0.55, h * 0.04, (90, 170, 80))
    px = im.load()
    for _ in range(w * h // 8):
        x, y = rnd.randrange(w), rnd.randrange(int(h * 0.6), h)
        px[x, y] = rnd.choice([SOLEIL[0], SOLEIL[1], LUNE[0], (240, 120, 170), (255, 255, 255)]) + (255,)


SCENES = [scene_equinox, scene_sun, scene_moon, scene_sea, scene_forest, scene_mountain, scene_aurora, scene_tower,
          scene_flowers]


ORIGINALES = ROOT / "tools" / "peintures"  # peintures de l'ancien pack remises telles quelles (voir CREDITS.txt)


def painting(name: str, w: int, h: int, n: int) -> bytes:
    if (ORIGINALES / f"{name}.png").exists():
        return (ORIGINALES / f"{name}.png").read_bytes()
    rnd = random.Random(f"eternalcraft-{name}")
    im = Image.new("RGBA", (w, h))
    SCENES[n % len(SCENES)](im, rnd)
    frame(im, (60, 40, 25))
    b = io.BytesIO()
    im.save(b, "PNG")
    return b.getvalue()


def pack_png() -> bytes:
    s = 128
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for k in range(12):
        a = k * math.pi / 6 + math.pi / 12
        if math.cos(a) < 0:  # rayons du cote soleil seulement
            dr.polygon([(64 + 63 * math.cos(a), 64 + 63 * math.sin(a)),
                        (64 + 44 * math.cos(a + 0.22), 64 + 44 * math.sin(a + 0.22)),
                        (64 + 44 * math.cos(a - 0.22), 64 + 44 * math.sin(a - 0.22))], fill=SOLEIL[1])
    dr.pieslice((14, 14, 114, 114), 90, 270, fill=SOLEIL[2])
    dr.pieslice((14, 14, 114, 114), 270, 90, fill=LUNE[2])
    dr.ellipse((70, 34, 100, 64), fill=LUNE[1])
    dr.ellipse((14, 14, 114, 114), outline=LISERE, width=4)
    b = io.BytesIO()
    im.save(b, "PNG")
    return b.getvalue()


# ------------------------------------------------------------------ interface
def remap(im: Image.Image, box, stops):
    """Recolore une zone : la luminosite de chaque pixel choisit une couleur du degrade, l'alpha est garde."""
    x0, y0, x1, y1 = box
    px = im.load()
    for y in range(y0, y1):
        for x in range(x0, x1):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255
            px[x, y] = gradient(stops, lum) + (a,)


def widgets(src: Path) -> bytes:
    im = Image.open(src).convert("RGBA")
    nuit = [(6, 8, 20), LUNE[3], LUNE[2], LUNE[1], LUNE[0]]
    jour = [(30, 12, 4), SOLEIL[3], SOLEIL[2], SOLEIL[1], SOLEIL[0]]
    remap(im, (0, 0, 182, 22), nuit)                         # barre d'objets
    remap(im, (0, 22, 24, 46), jour)                         # case selectionnee
    remap(im, (24, 22, 82, 46), nuit)                        # emplacements de la seconde main
    remap(im, (0, 46, 200, 66), [(10, 10, 16), (40, 44, 60), (90, 96, 120)])   # bouton desactive
    remap(im, (0, 66, 200, 86), nuit)                        # bouton
    remap(im, (0, 86, 200, 106), jour)                       # bouton survole
    b = io.BytesIO()
    im.save(b, "PNG")
    return b.getvalue()


def write_zip(path: Path, files: dict[str, bytes]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 11, 0, 0, 0))  # zip identique a chaque generation
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, files[name])
    print(path.relative_to(ROOT))


def write_packs(nom: str, files: dict[str, bytes]):
    """Deux copies identiques : resourcepacks (liste des options) et global_packs, toujours active en jeu
    meme si le joueur n'a aucun pack coche. Cette seconde copie l'emporte : ne jamais en oublier une."""
    write_zip(MC / "resourcepacks" / nom, files)
    write_zip(MC / "global_packs" / "required_resources" / nom, files)


def mcmeta(desc: str) -> bytes:
    return json.dumps({"pack": {"pack_format": 15, "description": desc}}, ensure_ascii=False, indent=2).encode()


def main(argv):
    if len(argv) != 2:
        raise SystemExit(__doc__)
    icon = pack_png()
    write_packs("Eternal Craft UI.zip", {
        "pack.mcmeta": mcmeta("§6Eternal Craft§r : boutons de l'§6é§9quinoxe"),
        "pack.png": icon,
        "assets/minecraft/textures/gui/widgets.png": widgets(Path(argv[1])),
    })
    files = {
        "pack.mcmeta": mcmeta("§6Eternal Craft§r : peintures"),
        "pack.png": icon,
        "CREDITS.txt": (ORIGINALES / "CREDITS.txt").read_bytes(),
        "paintings++.json": json.dumps({"paintings": [
            ({"name": n, "square": w} if w == h else {"name": n, "x": w, "y": h}) for n, w, h in PAINTINGS]}, indent=2).encode(),
    }
    for k, (n, w, h) in enumerate(PAINTINGS):
        files[f"assets/paintings/textures/painting/{n}.png"] = painting(n, w, h, k)
    write_packs("Eternal Craft Paintings.zip", files)
    # noms d'aliments : ceux du jeu de base, pour annuler les renommages de certains mods (role de l'ancien pack)
    lang = json.loads((ROOT / "tools" / "theme_noms_aliments.json").read_text(encoding="utf-8"))
    write_zip(MC / "global_packs" / "required_resources" / "Eternal Craft Assets.zip", {
        "pack.mcmeta": mcmeta("§6Eternal Craft§r"),
        "pack.png": icon,
        "assets/minecraft/lang/en_us.json": json.dumps(lang, ensure_ascii=False, indent=2).encode(),
    })


if __name__ == "__main__":
    main(sys.argv)
