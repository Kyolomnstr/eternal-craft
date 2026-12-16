"""Images du livre de quetes (0.11.0), toutes dessinees ici : bannieres, decors, cadres, titres de section,
chemin de la ligne principale et fleches. Theme de l'equinoxe : soleil orange jaunatre, lune bleu violace leger.
Une image de chapitre ne se traduit pas toute seule : chaque image avec du texte existe donc en deux fichiers de
meme taille, une seule langue par fichier. Le livre ne cite que l'anglais (chapitres/X.png) ; si le jeu est en
francais, kubejs/client_scripts/quetes_images_langue.js affiche chapitres/fr_fr/X.png a la place."""
import hashlib
import math
import random
import re
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import couleurs as C

NU = re.compile(r"&#[0-9A-Fa-f]{6}|&.")
# theme -> (ciel haut, ciel bas, silhouettes, teinte du decor)
THEMES = {
    "equinoxe": ((58, 52, 120), (250, 176, 96), ("montagnes", "collines", "sapins")),
    "champs": ((96, 120, 190), (252, 206, 120), ("collines", "collines", "epis")),
    "mer": ((40, 60, 130), (120, 190, 214), ("vagues", "vagues", "vagues")),
    "nether": ((48, 8, 14), (214, 84, 28), ("stalactites", "pics", "flammes")),
    "crepuscule": ((24, 26, 66), (96, 128, 140), ("sapins", "sapins", "sapins")),
    "ciel": ((112, 148, 222), (255, 224, 168), ("iles", "iles", "nuages")),
    "grotte": ((10, 18, 24), (44, 92, 84), ("stalactites", "pics", "champignons")),
    "ruche": ((110, 56, 8), (250, 182, 44), ("alveoles", "collines", "collines")),
    "sculk": ((4, 12, 22), (14, 86, 102), ("stalactites", "pics", "pics")),
    "fin": ((14, 8, 30), (120, 84, 160), ("iles", "tours", "iles")),
    "aventure": ((54, 40, 92), (226, 128, 84), ("montagnes", "tours", "collines")),
    "foret": ((34, 48, 84), (190, 160, 110), ("sapins", "arbres", "arbres")),
    "bibliotheque": ((30, 22, 44), (124, 84, 56), ("rayons", "rayons", "collines")),
    "engrenages": ((70, 40, 24), (240, 168, 72), ("roues", "usine", "roues")),
    "usine": ((44, 48, 74), (232, 148, 74), ("usine", "usine", "usine")),
    "reseau": ((14, 22, 54), (74, 110, 190), ("circuits", "tours", "circuits")),
    "espace": ((6, 6, 22), (64, 48, 110), ("planetes", "montagnes", "montagnes")),
    "arcanes": ((26, 18, 66), (150, 110, 206), ("runes", "cristaux", "cristaux")),
    "fleurs": ((70, 80, 160), (240, 180, 206), ("collines", "fleurs", "fleurs")),
    "braise": ((26, 14, 22), (200, 92, 34), ("usine", "pics", "flammes")),
}
DE_CHAPITRE = {
    "premiers_pas": "equinoxe", "stockage": "bibliotheque", "qualite_vie": "equinoxe", "decoration": "foret",
    "ferme_cuisine": "champs", "abeilles": "ruche", "peche": "mer", "elevage": "champs", "colonies": "aventure",
    "exploration": "aventure", "biomes": "foret", "nether": "nether", "crepuscule": "crepuscule", "aether": "ciel",
    "undergarden": "grotte", "bumblezone": "ruche", "alexscaves": "grotte", "profondeurs": "sculk", "fin": "fin",
    "boss": "aventure", "alexsmobs": "foret", "reliques": "mer", "equipement": "braise", "armes": "aventure",
    "eternite": "equinoxe", "bestiaire": "foret", "best_nuit": "crepuscule", "best_animaux": "champs", "best_alex": "foret",
    "best_eaux": "mer", "best_cavernes": "grotte", "best_nether_end": "nether", "best_crepuscule": "crepuscule",
    "best_ciel": "ciel", "best_profondeurs": "sculk", "best_pillards": "aventure", "best_legendes": "aventure",
    "armurerie": "braise", "arsenal": "braise", "herbier": "fleurs", "potager": "champs", "arboretum": "foret",
    "rucher": "ruche", "aquarium": "mer", "grande_table": "champs", "discotheque": "bibliotheque",
    "trophees": "aventure", "delices": "champs", "engrenages": "engrenages", "usines": "engrenages",
    "create_extras": "engrenages", "rails": "engrenages", "airs": "ciel", "mekanism": "usine", "immersive": "usine",
    "pneumaticcraft": "usine", "etoiles": "espace", "energie": "reseau", "ae2": "reseau", "integrated": "reseau",
    "ordinateurs": "reseau", "ars_nouveau": "arcanes", "botania": "fleurs", "malum": "arcanes", "forbidden": "arcanes",
    "embers": "braise", "hexerei": "crepuscule", "terramity": "fin", "terramity_tresors": "fin", "enchantements": "bibliotheque", "peches": "nether",
}


def _degrade(w, h, a, b):
    t = np.linspace(0, 1, h)[:, None, None] ** 1.3
    im = (np.array(a) * (1 - t) + np.array(b) * t) * np.ones((1, w, 1))
    return Image.fromarray(im.astype("uint8"), "RGB").convert("RGBA")


def _silhouette(genre, w, h, y, r, dr, coul):
    """Dessine une couche de decor ; y : hauteur moyenne de la ligne d'horizon (pixels)."""
    u = h / 100
    vague = lambda x, p, a: a * u * (math.sin(x / (p * u) + r0) + 0.5 * math.sin(x / (p * 0.41 * u) + r1))
    r0, r1 = r.uniform(0, 6), r.uniform(0, 6)
    sol = lambda p, a: dr.polygon([(0, h)] + [(x, y + vague(x, p, a)) for x in range(0, w + 9, 8)] + [(w, h)], fill=coul)
    if genre in ("collines", "vagues"):
        sol(*((60, 6) if genre == "collines" else (14, 2.5)))
    elif genre == "nuages":
        for _ in range(int(w / u / 12)):
            x, yy, s = r.uniform(0, w), y + r.uniform(0, 25) * u, r.uniform(8, 18) * u
            for k in range(4):
                dr.ellipse((x + k * s * 0.6 - s, yy - s * (0.5 + 0.3 * (k % 2)), x + k * s * 0.6 + s, yy + s * 0.6), fill=coul)
    elif genre == "montagnes":
        x, pts = -20 * u, [(0, h)]
        while x < w + 30 * u:
            pts += [(x, y + r.uniform(4, 14) * u), (x + 18 * u, y - r.uniform(8, 26) * u)]
            x += r.uniform(28, 44) * u
        dr.polygon(pts + [(w + 40 * u, h), (0, h)], fill=coul)
    elif genre == "pics":
        x = -5 * u
        while x < w:
            l, k = r.uniform(6, 16) * u, r.uniform(5, 30) * u
            dr.polygon([(x, h), (x + l / 2, y + 8 * u - k), (x + l, h)], fill=coul)
            x += l * 0.7
    elif genre == "stalactites":
        x = -5 * u
        while x < w:
            l, k = r.uniform(5, 14) * u, r.uniform(6, 34) * u
            dr.polygon([(x, 0), (x + l / 2, k), (x + l, 0)], fill=coul)
            x += l * 0.75
    elif genre == "flammes":
        sol(22, 3)
        for _ in range(int(w / u / 7)):
            x, k = r.uniform(0, w), r.uniform(8, 24) * u
            dr.polygon([(x - 4 * u, y + 8 * u), (x - 1 * u, y + 2 * u - k * 0.5), (x + 1.5 * u, y - k), (x + 4 * u, y + 8 * u)], fill=coul)
    elif genre == "sapins":
        sol(50, 3)
        x = 0
        while x < w:
            k = r.uniform(16, 38) * u
            for e in range(3):
                b = y + 5 * u - k * e * 0.27
                l = k * (0.26 - 0.06 * e)
                dr.polygon([(x - l, b), (x, b - k * 0.46), (x + l, b)], fill=coul)
            x += r.uniform(7, 17) * u
    elif genre in ("arbres", "champignons"):
        sol(50, 3)
        x = 0
        while x < w:
            k, s = r.uniform(14, 30) * u, r.uniform(6, 11) * u
            dr.rectangle((x - 1.2 * u, y - k + s, x + 1.2 * u, y + 8 * u), fill=coul)
            if genre == "arbres":
                for a, b, t in ((-0.6, 0.2, 0.8), (0.6, 0.1, 0.8), (0, -0.4, 1)):
                    dr.ellipse((x + a * s - s * t, y - k + b * s - s * t, x + a * s + s * t, y - k + b * s + s * t), fill=coul)
            else:
                dr.pieslice((x - s, y - k - s * 0.3, x + s, y - k + s * 1.5), 180, 360, fill=coul)
            x += r.uniform(14, 30) * u
    elif genre == "epis":
        sol(60, 4)
        for k in range(int(w / u / 2.2)):
            x, t = k * 2.2 * u + r.uniform(-1, 1) * u, r.uniform(8, 15) * u
            dr.line((x, y + 12 * u, x + u, y - t + 6 * u), fill=coul, width=max(1, int(0.5 * u)))
            dr.ellipse((x, y - t + 2 * u, x + 2 * u, y - t + 8 * u), fill=coul)
    elif genre == "iles":
        for _ in range(max(3, int(w / u / 55))):
            x, yy, l = r.uniform(0, w), y + r.uniform(-34, 16) * u, r.uniform(12, 28) * u
            dr.polygon([(x - l, yy), (x + l, yy), (x + l * 0.45, yy + l * 0.5), (x, yy + l * 0.85), (x - l * 0.4, yy + l * 0.45)], fill=coul)
            dr.ellipse((x - l, yy - 2.4 * u, x + l, yy + 2.4 * u), fill=coul)
            for k in (-0.5, 0.1, 0.55):
                dr.polygon([(x + k * l - 2.5 * u, yy), (x + k * l, yy - 9 * u), (x + k * l + 2.5 * u, yy)], fill=coul)
    elif genre == "tours":
        sol(60, 2)
        for _ in range(int(w / u / 34)):
            x, l, k = r.uniform(0, w), r.uniform(4, 8) * u, r.uniform(18, 42) * u
            dr.rectangle((x - l, y - k, x + l, h), fill=coul)
            for e in (-1, 0, 1):
                dr.rectangle((x + e * l * 0.85 - l * 0.25, y - k - 3 * u, x + e * l * 0.85 + l * 0.25, y - k), fill=coul)
    elif genre == "usine":
        sol(70, 1)
        x = 0
        while x < w:
            l, k = r.uniform(12, 26) * u, r.uniform(8, 20) * u
            dr.rectangle((x, y - k, x + l, h), fill=coul)
            if r.random() < 0.6:
                dr.rectangle((x + l * 0.2, y - k - r.uniform(10, 24) * u, x + l * 0.2 + 4 * u, y), fill=coul)
            else:
                for e in range(3):
                    dr.polygon([(x + e * l / 3, y - k), (x + e * l / 3, y - k - 5 * u), (x + (e + 1) * l / 3, y - k)], fill=coul)
            x += l + r.uniform(0, 8) * u
    elif genre == "roues":
        for _ in range(max(3, int(w / u / 45))):
            x, yy, s = r.uniform(0, w), y + r.uniform(-24, 18) * u, r.uniform(10, 26) * u
            n, a0 = r.choice((8, 10, 12)), r.uniform(0, 1)
            for k in range(n):
                a = a0 + 2 * math.pi * k / n
                pts = [(x + s * f * math.cos(a + d), yy + s * f * math.sin(a + d)) for f, d in ((0.9, -0.16), (1.22, -0.1), (1.22, 0.1), (0.9, 0.16))]
                dr.polygon(pts, fill=coul)
            dr.ellipse((x - s, yy - s, x + s, yy + s), outline=coul, width=int(s * 0.34))
            dr.ellipse((x - s * 0.22, yy - s * 0.22, x + s * 0.22, yy + s * 0.22), fill=coul)
            for k in range(4):
                a = a0 + math.pi * k / 4
                dr.line((x - s * 0.8 * math.cos(a), yy - s * 0.8 * math.sin(a), x + s * 0.8 * math.cos(a), yy + s * 0.8 * math.sin(a)), fill=coul, width=int(s * 0.12))
    elif genre == "alveoles":
        s = 9 * u
        for j in range(int(h / s / 1.5) + 2):
            for i in range(int(w / s / 1.73) + 2):
                if r.random() < 0.45:
                    x, yy = (i + 0.5 * (j % 2)) * s * 1.73, j * s * 1.5
                    pts = [(x + s * 0.9 * math.cos(math.pi / 6 + k * math.pi / 3), yy + s * 0.9 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
                    dr.polygon(pts, outline=coul, width=max(1, int(1.2 * u)))
    elif genre == "cristaux":
        sol(50, 2)
        for _ in range(int(w / u / 16)):
            x, k, l, p = r.uniform(0, w), r.uniform(14, 38) * u, r.uniform(2.5, 6) * u, r.uniform(-6, 6) * u
            dr.polygon([(x - l, y + 8 * u), (x - l + p, y - k * 0.75), (x + p, y - k), (x + l + p, y - k * 0.7), (x + l, y + 8 * u)], fill=coul)
    elif genre == "fleurs":
        sol(60, 4)
        for _ in range(int(w / u / 10)):
            x, k, s = r.uniform(0, w), r.uniform(10, 28) * u, r.uniform(2, 4) * u
            dr.line((x, y + 10 * u, x, y - k), fill=coul, width=max(1, int(0.7 * u)))
            for a in range(5):
                b = a * 2 * math.pi / 5 - math.pi / 2
                dr.ellipse((x + s * math.cos(b) - s * 0.75, y - k + s * math.sin(b) - s * 0.75, x + s * math.cos(b) + s * 0.75, y - k + s * math.sin(b) + s * 0.75), fill=coul)
    elif genre == "rayons":
        for j in range(5):
            yy = h * (0.2 + 0.2 * j) + r.uniform(-1, 1) * u
            dr.rectangle((0, yy, w, yy + 1.4 * u), fill=coul)
            x = r.uniform(0, 6) * u
            while x < w:
                l, k = r.uniform(1.6, 3.6) * u, r.uniform(8, 15) * u
                if r.random() < 0.8:
                    dr.rectangle((x, yy - k, x + l, yy), fill=coul)
                x += l + 0.5 * u
    elif genre == "circuits":
        for _ in range(int(w / u / 12)):
            x, yy = r.uniform(0, w), r.uniform(0.1, 1) * h
            for _ in range(3):
                l = r.uniform(10, 34) * u * r.choice((-1, 1))
                nx, ny = (x + l, yy) if r.random() < 0.6 else (x + l * 0.4, yy + l * 0.4)
                dr.line((x, yy, nx, ny), fill=coul, width=max(1, int(0.8 * u)))
                x, yy = nx, ny
            dr.ellipse((x - 1.8 * u, yy - 1.8 * u, x + 1.8 * u, yy + 1.8 * u), fill=coul)
    elif genre == "runes":
        for _ in range(int(w / u / 60) + 1):
            x, yy, s = r.uniform(0, w), r.uniform(0.2, 0.7) * h, r.uniform(16, 30) * u
            e = max(1, int(0.8 * u))
            dr.ellipse((x - s, yy - s, x + s, yy + s), outline=coul, width=e)
            dr.ellipse((x - s * 0.8, yy - s * 0.8, x + s * 0.8, yy + s * 0.8), outline=coul, width=e)
            a0 = r.uniform(0, 1)
            for q in (0, math.pi / 3):
                dr.polygon([(x + s * 0.8 * math.cos(a0 + q + k * 2 * math.pi / 3), yy + s * 0.8 * math.sin(a0 + q + k * 2 * math.pi / 3)) for k in range(3)], outline=coul, width=e)
    elif genre == "planetes":
        for k in (0.24, 0.5, 0.77):  # entre le soleil et la lune
            x, yy, s = (k + r.uniform(-0.03, 0.03)) * w, r.uniform(0.15, 0.35) * h, r.uniform(6, 14) * u
            dr.ellipse((x - s, yy - s, x + s, yy + s), fill=coul)
            dr.ellipse((x - s * 1.7, yy - s * 0.35, x + s * 1.7, yy + s * 0.35), outline=coul, width=max(1, int(0.9 * u)))


def scene(theme, w, h, graine=0, astres=True):
    haut, bas, couches = THEMES[theme]
    r = random.Random(f"{theme}{graine}")
    im = _degrade(w, h, haut, bas)
    u = h / 100
    plan = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(plan)
    sombre = sum(haut) < 260
    for _ in range(int(w * h / u / u / (90 if sombre else 260)) if astres else 0):
        x, y, s = r.uniform(0, w), r.uniform(0, h * 0.7), r.choice((0.25, 0.35, 0.6)) * u
        dr.ellipse((x - s, y - s, x + s, y + s), fill=(240, 240, 255, r.randint(60, 200)))
    if astres:
        for x, c1, c2, s in ((w * 0.1, C.SOLEIL[1], C.SOLEIL[0], 15 * u), (w * 0.9, C.LUNE[1], C.LUNE[0], 13 * u)):
            halo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            hd = ImageDraw.Draw(halo)
            hd.ellipse((x - 2.4 * s, h * 0.31 - 2.4 * s, x + 2.4 * s, h * 0.31 + 2.4 * s), fill=c1 + (120,))
            im = Image.alpha_composite(im, halo.filter(ImageFilter.GaussianBlur(s * 0.9)))
            dr.ellipse((x - s, h * 0.31 - s, x + s, h * 0.31 + s), fill=c1 + (255,))
            dr.ellipse((x - s * 0.8, h * 0.31 - s * 0.8, x + s * 0.8, h * 0.31 + s * 0.8), fill=c2 + (255,))
            if c1 == C.LUNE[1]:
                for a, b, t in ((-0.3, -0.2, 0.2), (0.3, 0.25, 0.26), (0.1, -0.45, 0.12)):
                    dr.ellipse((x + s * (a - t), h * 0.31 + s * (b - t), x + s * (a + t), h * 0.31 + s * (b + t)), fill=c1 + (255,))
    im = Image.alpha_composite(im, plan)
    for k, genre in enumerate(couches):
        f = (0.62, 0.4, 0.2)[k]
        coul = tuple(int((haut[j] * 0.55 + bas[j] * 0.45) * f) for j in range(3)) + (255,)
        n = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        _silhouette(genre, w, h, h * ((0.7 if astres else 0.62) + 0.11 * k), r, ImageDraw.Draw(n), coul)
        im = Image.alpha_composite(im, n)
    return im


def police(nom, t):
    for f in {"titre": ("georgiab.ttf", "timesbd.ttf"), "ital": ("georgiaz.ttf", "timesbi.ttf")}[nom]:
        try:
            return ImageFont.truetype("C:/Windows/Fonts/" + f, t)
        except OSError:
            pass
    return ImageFont.load_default(size=t)


def ecrit(txt, taille, nom="titre", a=C.SOLEIL[1], b=C.LUNE[1], clair=0.35):
    """Texte en degrade, avec ombre, sur fond transparent, rogne au plus juste."""
    f = police(nom, taille)
    g = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), txt, font=f)
    w, h, m = g[2] - g[0], g[3] - g[1], max(3, taille // 8)
    masque = Image.new("L", (w + 2 * m, h + 2 * m), 0)
    ImageDraw.Draw(masque).text((m - g[0], m - g[1]), txt, font=f, fill=255)
    coul = np.zeros((h + 2 * m, w + 2 * m, 3), "uint8")
    for x in range(w + 2 * m):
        c = C.fusion(x / (w + 2 * m - 1), a, b)
        coul[:, x] = [int(v + (255 - v) * clair) for v in c]
    out = Image.new("RGBA", masque.size, (0, 0, 0, 0))
    ombre = masque.filter(ImageFilter.GaussianBlur(m * 0.5)).point(lambda v: min(255, int(v * 2.2)))
    out.paste((14, 10, 30, 255), (0, 0), ombre)
    out.paste(Image.fromarray(coul, "RGB"), (0, 0), masque)
    return out


class Images:
    """Ecrit les images et les pose dans les chapitres."""
    def __init__(self, M, dest: Path):
        self.M, self.dest = M, dest
        self.faites = set()
        (dest / "chapitres" / "fr_fr").mkdir(parents=True, exist_ok=True)

    def ecrire(self, nom, im, couleurs=0):
        if nom not in self.faites:
            self.faites.add(nom)
            if couleurs:
                im = im.quantize(couleurs, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
            im.save(self.dest / "chapitres" / f"{nom}.png", optimize=True)

    def pose(self, c, nom, x, y, w, h, ordre, tourne=0.0):
        # dans FTB Quests, une case mesure 1,75 x zoom, mais une image de largeur 1 seulement 1,5 x zoom
        d = {"x": round(x, 3), "y": round(y, 3), "width": round(w * 7 / 6, 3), "height": round(h * 7 / 6, 3), "rotation": tourne,
             "image": f"{self.M.NS}:textures/quests/chapitres/{nom}.png", "order": ordre}
        c.images.append(d)

    def textes(self, nom, dessine):
        """Ecrit une image avec texte dans chaque langue : dessine(lang) -> image. Les deux ont la meme taille."""
        tailles = set()
        for lang, chemin in (("en_us", nom), ("fr_fr", f"fr_fr/{nom}")):
            im = dessine(lang)
            tailles.add(im.size)
            self.ecrire(chemin, im, 96)
        if len(tailles) > 1:
            raise SystemExit(f"image {nom} : tailles differentes selon la langue {tailles}")

    def nu(self, texte, lang):
        return NU.sub("", self.M.LANG[lang][texte.strip("{}")[0:]]).strip()

    def plaque(self, c, s):
        """Titre d'une section : numero et nom, dans une seule langue par image. Renvoie (image, largeur)."""
        nom = f"section_{c.key}_{s}"
        mots = {lang: ecrit(self.nu(c.sections[s], lang), 46) for lang in ("en_us", "fr_fr")}
        larg = 96 + max(t.width for t in mots.values()) + 14
        rond = Image.new("L", (96, 96), 0)
        ImageDraw.Draw(rond).ellipse((6, 6, 90, 90), fill=255)
        g = Image.new("RGB", (96, 96))
        px = g.load()
        a, b = {"soleil": (C.SOLEIL[0], C.SOLEIL[2]), "lune": (C.LUNE[0], C.LUNE[2])}.get(c.voie, (C.SOLEIL[1], C.LUNE[1]))
        for x in range(96):
            for y in range(96):
                px[x, y] = C.fusion((x + y) / 190, a, b)

        def dessine(lang):
            im = Image.new("RGBA", (larg, 96), (0, 0, 0, 0))
            im.paste(g, (0, 0), rond)
            n = ImageDraw.Draw(im)
            n.ellipse((6, 6, 90, 90), outline=C.LISERE + (255,), width=4)
            num = self.M.ROMAN[min(s, 9)]
            f = police("titre", 40 if len(num) < 3 else 30)
            bx = n.textbbox((0, 0), num, font=f)
            n.text((48 - (bx[0] + bx[2]) / 2, 48 - (bx[1] + bx[3]) / 2), num, font=f, fill=(24, 18, 40, 255))
            im.alpha_composite(mots[lang], (100, max(0, 48 - mots[lang].height // 2)))
            return im

        self.textes(nom, dessine)
        return nom, 1.7 * larg / 96

    def cadre(self, c, x, y, w, h):
        v = c.voie
        if f"cadre_{v}_fond" not in self.faites:
            a, b = {"soleil": (C.SOLEIL[1], C.SOLEIL[2]), "lune": (C.LUNE[1], C.LUNE[2])}.get(v, (C.SOLEIL[1], C.LUNE[1]))
            fond = Image.new("RGBA", (128, 64))
            px = fond.load()
            for i in range(128):
                k = C.fusion(i / 127, a, b)
                for j in range(64):
                    px[i, j] = tuple(int(z * 0.13 + n * 0.5) for z, n in zip(k, C.NUIT)) + (208,)
            self.ecrire(f"cadre_{v}_fond", fond)
            bord = Image.new("RGBA", (256, 16), (0, 0, 0, 0))
            px = bord.load()
            for i in range(256):
                k = C.fusion(i / 255, a, b)
                for j in range(16):
                    d = abs(j - 7.5)
                    px[i, j] = (k + (255,)) if d < 3 else (tuple(int(z * 0.4) for z in k) + (230,) if d < 5.5 else (0, 0, 0, 0))
            self.ecrire(f"cadre_{v}_bord", bord)
            for nom, k in (("g", a), ("d", b)):
                ver = Image.new("RGBA", (16, 64), (0, 0, 0, 0))
                px = ver.load()
                for i in range(16):
                    d = abs(i - 7.5)
                    for j in range(64):
                        px[i, j] = (k + (255,)) if d < 3 else (tuple(int(z * 0.4) for z in k) + (230,) if d < 5.5 else (0, 0, 0, 0))
                self.ecrire(f"cadre_{v}_{nom}", ver)
                coin = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
                dr = ImageDraw.Draw(coin)
                dr.polygon([(32, 2), (62, 32), (32, 62), (2, 32)], fill=tuple(int(z * 0.4) for z in k) + (255,))
                dr.polygon([(32, 10), (54, 32), (32, 54), (10, 32)], fill=k + (255,))
                dr.polygon([(32, 20), (44, 32), (32, 44), (20, 32)], fill=C.LISERE + (255,))
                self.ecrire(f"cadre_{v}_coin_{nom}", coin)
        e = 0.3
        self.pose(c, f"cadre_{v}_fond", x + w / 2, y + h / 2, w, h, 0)
        for yy in (y, y + h):
            self.pose(c, f"cadre_{v}_bord", x + w / 2, yy, w, e, 1)
        for xx, n in ((x, "g"), (x + w, "d")):
            self.pose(c, f"cadre_{v}_{n}", xx, y + h / 2, e, h, 1)
            for yy in (y, y + h):
                self.pose(c, f"cadre_{v}_coin_{n}", xx, yy, 0.8, 0.8, 2)

    def chemin(self, c, x0, x1, y):
        if "chemin" not in self.faites:
            a = np.zeros((48, 512, 4), "uint8")
            for i in range(512):
                k = C.fusion(i / 511, C.SOLEIL[1], C.LUNE[1])
                for j in range(48):
                    d = abs(j - 23.5) / 24
                    o = 235 if d < 0.22 else int(150 * max(0, 1 - (d - 0.22) / 0.78) ** 2)
                    a[j, i] = (*[int(z + (255 - z) * (0.45 if d < 0.1 else 0.0)) for z in k], o)
            self.ecrire("chemin", Image.fromarray(a, "RGBA"))
        self.pose(c, "chemin", (x0 + x1) / 2, y, x1 - x0, 0.6, 3)

    def fleche(self):
        im = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
        g = Image.new("RGBA", (96, 96))
        px = g.load()
        for i in range(96):
            for j in range(96):
                px[i, j] = C.fusion(i / 95, C.SOLEIL[1], C.LUNE[1]) + (255,)
        m = Image.new("L", (96, 96), 0)
        ImageDraw.Draw(m).polygon([(8, 34), (48, 34), (48, 10), (90, 48), (48, 86), (48, 62), (8, 62)], fill=255)
        gros = m.filter(ImageFilter.MaxFilter(7))
        im.paste((20, 14, 40, 255), (0, 0), gros)
        im.paste(g, (0, 0), m)
        self.ecrire("fleche", im)

    def banniere(self, c, haut, largeur, bas):
        """Banniere du chapitre (au-dessus des cadres) et decor derriere tout le chapitre."""
        theme = DE_CHAPITRE[c.key]
        nom = f"banniere_{theme}"
        if nom not in self.faites:
            im = scene(theme, 1200, 240)
            m = Image.new("L", im.size, 0)
            ImageDraw.Draw(m).rounded_rectangle((0, 0, 1199, 239), radius=26, fill=255)
            dr = ImageDraw.Draw(im)
            for x in range(0, 1200, 4):
                k = C.fusion(x / 1199, C.SOLEIL[1], C.LUNE[1]) + (255,)
                dr.rectangle((x, 0, x + 4, 7), fill=k)
                dr.rectangle((x, 232, x + 4, 239), fill=k)
            dr.rounded_rectangle((2, 2, 1197, 237), radius=24, outline=C.LISERE + (255,), width=4)
            im.putalpha(m)
            self.ecrire(nom, im.resize((900, 180), Image.LANCZOS))
            v = scene(theme, 480, 120, 2)
            m = Image.new("L", v.size, 0)
            ImageDraw.Draw(m).rounded_rectangle((0, 0, 479, 119), radius=14, fill=255)
            ImageDraw.Draw(v).rounded_rectangle((1, 1, 478, 118), radius=13, outline=C.LISERE + (255,), width=3)
            v.putalpha(m)
            self.ecrire(f"vignette_{theme}", v)
            d = scene(theme, 1000, 800, 1, astres=False).convert("RGB")
            d = Image.blend(d, Image.new("RGB", d.size, C.NUIT), 0.35).convert("RGBA")
            m = Image.new("L", d.size, 0)
            ImageDraw.Draw(m).rounded_rectangle((30, 30, 969, 769), radius=34, fill=225)
            d.putalpha(m.filter(ImageFilter.GaussianBlur(12)))
            self.ecrire(f"decor_{theme}", d.resize((640, 512), Image.LANCZOS))
        mots = {lang: ecrit(self.nu(c.title, lang), 92) for lang in ("en_us", "fr_fr")}
        W, H = max(t.width for t in mots.values()), max(t.height for t in mots.values())

        def dessine(lang):
            im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            im.alpha_composite(mots[lang], ((W - mots[lang].width) // 2, (H - mots[lang].height) // 2))
            return im

        self.textes(f"titre_{c.key}", dessine)
        w = min(24.0, max(18.0, largeur * 0.72))
        h = w / 5
        y = haut - 1.3 - h / 2
        k = min(h * 0.5 / H, w * 0.66 / W)
        self.pose(c, f"decor_{theme}", 0.0, (bas + haut - 2.2 - h) / 2, (largeur + 5.0) * 1.06, (bas - haut + h + 5.6) * 1.1, -5)
        self.pose(c, nom, 0.0, y, w, h, 1)
        self.pose(c, f"titre_{c.key}", 0.0, y, W * k, H * k, 2)
