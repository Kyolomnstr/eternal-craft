"""Outils de release du modpack Eternal Craft.

Usage (depuis la racine de l'instance Prism) :
    python tools/eternal.py lock               # met a jour modlist.json depuis minecraft/mods
    python tools/eternal.py update notes/maj.json  # met a jour des mods de l'instance (liste JSON)
    python tools/eternal.py pack 0.2.0         # regenere pack/ (packwiz, mise a jour auto)
    python tools/eternal.py notes 0.2.0        # notes de version + CHANGELOG.md
    python tools/eternal.py starters 0.2.0     # zips de depart client (Prism) et serveur
    python tools/eternal.py build 0.2.0        # ancien zip CurseForge (avant packwiz)

Le dossier pack/ est lu par packwiz-installer a chaque lancement : les joueurs
recoivent les mises a jour poussees sur la branche main de GitHub.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import subprocess
import sys
import tomllib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MC = ROOT / "minecraft"
MODS = MC / "mods"
INDEX = MODS / ".index"
DIST = ROOT / "dist"
MODLIST = ROOT / "modlist.json"
CHANGELOG = ROOT / "CHANGELOG.md"
UNRELEASED = ROOT / "notes" / "unreleased.md"

PACK_NAME = "Eternal Craft"
PACK_AUTHOR = "kyolo"

# Dossiers de minecraft/ copies dans le zip (et suivis par git).
OVERRIDE_DIRS = [
    "config",
    "defaultconfigs",
    "kubejs",
    "resourcepacks",
    "shaderpacks",
    "global_packs",
    "tacz",
    "schematics",
]
# Seuls ces plans Create sont publics : le reste de schematics/ est personnel.
SCHEMATICS = ("schematics/aeronef_steampunk_final.nbt", "schematics/aeronef_final_programs/")
OVERRIDE_FILES = ["icon.png"]
# Contenu regenere par les mods : jamais copie.
OVERRIDE_EXCLUDE = ["tacz/tacz_default_gun"]


# --------------------------------------------------------------------------- mods

def sha1(path: Path) -> str:
    h = hashlib.sha1()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_index() -> dict[str, dict]:
    """Metadonnees Prism (mods/.index/*.pw.toml), indexees par nom de fichier."""
    out = {}
    if not INDEX.is_dir():
        return out
    for f in INDEX.glob("*.pw.toml"):
        data = tomllib.loads(f.read_text(encoding="utf-8"))
        out[data["filename"]] = data
    return out


def scan_mods() -> list[dict]:
    index = read_index()
    mods = []
    for jar in sorted(MODS.iterdir(), key=lambda p: p.name.lower()):
        if not jar.is_file():
            continue
        enabled = jar.suffix == ".jar"
        if not enabled and not jar.name.endswith(".jar.disabled"):
            continue
        filename = jar.name[: -len(".disabled")] if not enabled else jar.name
        meta = index.get(filename)
        entry = {"filename": filename, "enabled": enabled}
        update = (meta or {}).get("update", {})
        if meta and "curseforge" in update:
            entry |= {
                "name": meta.get("name", filename),
                "version": meta.get("x-prismlauncher-version-number", ""),
                "source": "curseforge",
                "project_id": int(update["curseforge"]["project-id"]),
                "file_id": int(update["curseforge"]["file-id"]),
            }
        elif meta and "modrinth" in update:
            entry |= {
                "name": meta.get("name", filename),
                "version": meta.get("x-prismlauncher-version-number", ""),
                "source": "modrinth",
                "project_id": update["modrinth"]["mod-id"],
                "file_id": update["modrinth"]["version"],
            }
        else:
            entry |= {
                "name": filename.removesuffix(".jar"),
                "version": "",
                "source": "local",
                "project_id": filename.removesuffix(".jar"),
                "file_id": None,
            }
        entry["sha1"] = (meta or {}).get("download", {}).get("hash") or sha1(jar)
        entry["side"] = (meta or {}).get("side", "")
        mods.append(entry)
    mods.sort(key=lambda m: m["name"].lower())
    return mods


def cmd_update(spec_path: str):
    """Met a jour des mods de l'instance Prism depuis une liste (JSON).

    Chaque entree : {"old": "ancien.jar", "modrinth": "<version id>"}
                 ou {"old": "ancien.jar", "curseforge": <file id>, "filename": "nouveau.jar"}.
    Sans "old", le mod est ajoute : il faut alors "slug", "name", "side" et, pour CurseForge, "project".
    Le nouveau jar est telecharge et verifie (empreinte), la fiche Prism (.index) est
    reecrite, l'ancien jar est range dans minecraft/mods-retires/ancien-<version du pack>/.
    """
    import shutil
    import urllib.parse
    import urllib.request

    ua = {"User-Agent": "eternal-craft-pack-tool"}

    def get(url: str) -> bytes:
        with urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=300) as r:
            return r.read()

    def q(s: str) -> str:
        # chaine TOML : litterale si possible, sinon chaine "basique" echappee
        if "'" not in s and "\n" not in s:
            return "'" + s + "'"
        return json.dumps(s, ensure_ascii=False)

    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    pack_version = tomllib.loads((PACK / "pack.toml").read_text(encoding="utf-8"))["version"]
    retired = MC / "mods-retires" / f"ancien-{pack_version}"
    retired.mkdir(parents=True, exist_ok=True)
    by_file = {}
    for f in INDEX.glob("*.pw.toml"):
        data = tomllib.loads(f.read_text(encoding="utf-8"))
        by_file[data["filename"]] = (f, data)

    for e in spec:
        if e.get("old") and e["old"] in by_file:
            meta_path, meta = by_file[e["old"]]
        elif e.get("old") and "modrinth" in e:  # jar pose a la main, sans fiche Prism : on la cree
            v0 = json.loads(get(f"https://api.modrinth.com/v2/version/{e['modrinth']}"))
            p = json.loads(get(f"https://api.modrinth.com/v2/project/{v0['project_id']}"))
            meta_path = INDEX / f"{p['slug']}.pw.toml"
            meta = {"name": p["title"], "side": ""}
        else:  # nouveau mod : {"slug", "name", "side", "curseforge"/"modrinth", "project" (id CurseForge)}
            meta_path = INDEX / f"{e['slug']}.pw.toml"
            meta = {"name": e["name"], "side": e.get("side", ""), "update": {"curseforge": {"project-id": e.get("project")}}}
            e = dict(e, old="")
        head = f"name = {q(meta['name'])}\nside = {q(meta.get('side', ''))}\nx-prismlauncher-loaders = [ 'forge' ]\nx-prismlauncher-mc-versions = [ '1.20.1' ]\n"
        if "modrinth" in e:
            v = json.loads(get(f"https://api.modrinth.com/v2/version/{e['modrinth']}"))
            f = next((x for x in v["files"] if x.get("primary")), v["files"][0])
            data = get(f["url"])
            if hashlib.sha512(data).hexdigest() != f["hashes"]["sha512"]:
                raise SystemExit(f"empreinte incorrecte : {f['filename']}")
            new_name = f["filename"]
            text = (
                f"filename = {q(new_name)}\n{head}"
                f"x-prismlauncher-release-type = {q(v['version_type'])}\nx-prismlauncher-version-number = {q(v['version_number'])}\n\n"
                f"[download]\nhash = {q(f['hashes']['sha512'])}\nhash-format = 'sha512'\nmode = 'url'\nurl = {q(f['url'])}\n\n"
                f"[update.modrinth]\nmod-id = {q(v['project_id'])}\nversion = {q(v['id'])}\n"
            )
        else:
            fid = str(e["curseforge"])
            new_name = e["filename"]
            data = get(f"https://mediafilez.forgecdn.net/files/{int(fid) // 1000}/{int(fid) % 1000}/{urllib.parse.quote(new_name)}")
            text = (
                f"filename = {q(new_name)}\n{head}"
                f"x-prismlauncher-release-type = 'release'\nx-prismlauncher-version-number = {q(new_name.removesuffix('.jar'))}\n\n"
                f"[download]\nhash = {q(hashlib.sha1(data).hexdigest())}\nhash-format = 'sha1'\nmode = 'metadata:curseforge'\nurl = ''\n\n"
                f"[update.curseforge]\nfile-id = {fid}\nproject-id = {meta['update']['curseforge']['project-id']}\n"
            )
        (MODS / new_name).write_bytes(data)
        old_jar = MODS / e["old"] if e["old"] else None
        if old_jar is not None and old_jar.is_file() and old_jar.name != new_name:
            shutil.move(str(old_jar), retired / old_jar.name)
        meta_path.write_text(text, encoding="utf-8", newline="\n")
        print(f"{meta['name']} : {e['old']} -> {new_name}")


def cmd_lock() -> list[dict]:
    mods = scan_mods()
    MODLIST.write_text(json.dumps(mods, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    counts = {}
    for m in mods:
        counts[m["source"]] = counts.get(m["source"], 0) + 1
    print(f"modlist.json : {len(mods)} mods {counts}")
    return mods


# ---------------------------------------------------------------------- git utils

def git(*args: str) -> str:
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip())
    return r.stdout


def previous_tag() -> str | None:
    try:
        return git("describe", "--tags", "--abbrev=0", "--match", "v*").strip() or None
    except RuntimeError:
        return None


def mods_at(tag: str) -> list[dict]:
    try:
        return json.loads(git("show", f"{tag}:modlist.json"))
    except (RuntimeError, json.JSONDecodeError):
        return []


def changed_overrides(tag: str) -> list[tuple[str, str]]:
    """Fichiers de config/scripts modifies depuis le tag (index git)."""
    paths = [f"minecraft/{d}" for d in OVERRIDE_DIRS]
    out = git("diff", "--cached", "--name-status", "--no-renames", tag, "--", *paths)
    labels = {"A": "ajoute", "M": "modifie", "D": "supprime"}
    res = []
    for line in out.splitlines():
        status, _, path = line.partition("\t")
        res.append((labels.get(status[:1], status), path.removeprefix("minecraft/")))
    return res


# ---------------------------------------------------------------------- changelog

def mod_key(m: dict) -> str:
    return f'{m["source"]}:{m["project_id"]}'


def label(m: dict) -> str:
    v = f' ({m["version"]})' if m.get("version") and m["version"] != m["filename"] else ""
    return f'{m["name"]}{v}'


def build_notes(version: str, mods: list[dict], tag: str | None) -> str:
    today = dt.date.today().isoformat()
    lines = [f"## {version} ({today})", ""]

    if UNRELEASED.exists():
        extra = UNRELEASED.read_text(encoding="utf-8").strip()
        if extra:
            lines += [extra, ""]

    enabled = [m for m in mods if m["enabled"]]
    if tag is None:
        lines += [
            f"Version initiale d'Eternal Craft, basee sur Valhelsia 6 (6.2.3) avec les ajouts deja faits.",
            "",
            f"- Minecraft 1.20.1, Forge {forge_version()}",
            f"- {len(enabled)} mods actifs",
            "",
            "<details><summary>Liste complete des mods</summary>",
            "",
            *[f"- {label(m)}" for m in enabled],
            "",
            "</details>",
            "",
        ]
        return "\n".join(lines)

    old = {mod_key(m): m for m in mods_at(tag) if m["enabled"]}
    new = {mod_key(m): m for m in enabled}
    added = [new[k] for k in new if k not in old]
    removed = [old[k] for k in old if k not in new]
    updated = [(old[k], new[k]) for k in new if k in old and old[k]["sha1"] != new[k]["sha1"]]
    # Meme mod passe d'une source a l'autre (CurseForge -> Modrinth) : la cle change, le nom reste.
    removed_by_name = {m["name"]: m for m in removed}
    for m in list(added):
        o = removed_by_name.pop(m["name"], None)
        if o is not None:
            added.remove(m)
            removed.remove(o)
            updated.append((o, m))
    # Jar pose a la main (nom = nom du fichier) qui recoit une fiche : meme debut de nom de fichier.
    def stem(x: dict) -> str:
        return x["filename"].lower().replace("_", "-").split("-")[0]
    removed_by_stem = {stem(m): m for m in removed}
    for m in list(added):
        o = removed_by_stem.pop(stem(m), None)
        if o is not None and o in removed:
            added.remove(m)
            removed.remove(o)
            updated.append((o, m))
    # Meme fichier recu d'une autre source (CurseForge / Modrinth) : pas une mise a jour.
    updated = [(o, n) for o, n in updated if o["filename"] != n["filename"]]

    def section(title: str, items: list[str]):
        if items:
            lines.extend([f"### {title}", "", *sorted(items, key=str.lower), ""])

    section("Mods ajoutes", [f"- {label(m)}" for m in added])
    section("Mods retires", [f"- {label(m)}" for m in removed])
    section(
        "Mods mis a jour",
        [f'- {n["name"]} : {o.get("version") or o["filename"]} -> {n.get("version") or n["filename"]}' for o, n in updated],
    )
    overrides = changed_overrides(tag)
    if overrides:
        lines += [
            f"### Configs et scripts ({len(overrides)} fichiers)",
            "",
            "<details><summary>Detail</summary>",
            "",
            *[f"- {path} ({what})" for what, path in overrides],
            "",
            "</details>",
            "",
        ]
    if not (added or removed or updated or overrides):
        lines += ["Aucun changement de mods ni de configs.", ""]
    lines += [f"{len(enabled)} mods actifs.", ""]
    return "\n".join(lines)


def prepend_changelog(notes: str):
    head = "# Changelog Eternal Craft\n\n"
    body = CHANGELOG.read_text(encoding="utf-8").removeprefix(head) if CHANGELOG.exists() else ""
    CHANGELOG.write_text(head + notes.rstrip() + "\n\n" + body.lstrip(), encoding="utf-8")


# ---------------------------------------------------------------------------- zip

def forge_version() -> str:
    pack = json.loads((ROOT / "mmc-pack.json").read_text(encoding="utf-8"))
    comps = {c["uid"]: c["version"] for c in pack["components"]}
    return comps["net.minecraftforge"]


def mc_version() -> str:
    pack = json.loads((ROOT / "mmc-pack.json").read_text(encoding="utf-8"))
    return {c["uid"]: c["version"] for c in pack["components"]}["net.minecraft"]


def modlist_html(mods: list[dict]) -> str:
    items = []
    for m in mods:
        if not m["enabled"]:
            continue
        name = html.escape(label(m))
        if m["source"] == "curseforge":
            items.append(f'<li><a href="https://www.curseforge.com/projects/{m["project_id"]}">{name}</a></li>')
        elif m["source"] == "modrinth":
            items.append(f'<li><a href="https://modrinth.com/mod/{m["project_id"]}">{name}</a></li>')
        else:
            items.append(f"<li>{name}</li>")
    return "<ul>\n" + "\n".join(items) + "\n</ul>\n"


def prive(rel: str) -> bool:
    return rel.startswith("schematics/") and not rel.startswith(SCHEMATICS)


def excluded(rel: str) -> bool:
    return prive(rel) or any(rel == e or rel.startswith(e + "/") for e in OVERRIDE_EXCLUDE)


def build_zip(version: str, mods: list[dict]) -> Path:
    DIST.mkdir(exist_ok=True)
    out = DIST / f"EternalCraft-{version}.zip"
    manifest = {
        "minecraft": {
            "version": mc_version(),
            "modLoaders": [{"id": f"forge-{forge_version()}", "primary": True}],
        },
        "manifestType": "minecraftModpack",
        "manifestVersion": 1,
        "name": PACK_NAME,
        "version": version,
        "author": PACK_AUTHOR,
        "files": [
            {"projectID": m["project_id"], "fileID": m["file_id"], "required": True}
            for m in mods
            if m["enabled"] and m["source"] == "curseforge"
        ],
        "overrides": "overrides",
    }
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr("manifest.json", json.dumps(manifest, indent=2))
        z.writestr("modlist.html", modlist_html(mods))
        for d in OVERRIDE_DIRS:
            base = MC / d
            if not base.is_dir():
                continue
            for f in sorted(base.rglob("*")):
                rel = f.relative_to(MC).as_posix()
                if f.is_file() and not excluded(rel):
                    z.write(f, f"overrides/{rel}")
        for name in OVERRIDE_FILES:
            if (MC / name).is_file():
                z.write(MC / name, f"overrides/{name}")
        # Mods hors CurseForge (Modrinth ou fichiers locaux) : embarques tels quels.
        for m in mods:
            if m["enabled"] and m["source"] != "curseforge":
                z.write(MODS / m["filename"], f'overrides/mods/{m["filename"]}')
    return out


def cmd_build(version: str):
    version = version.removeprefix("v")
    mods = cmd_lock()
    tag = previous_tag()
    notes = build_notes(version, mods, tag)
    DIST.mkdir(exist_ok=True)
    notes_file = DIST / f"release-notes-{version}.md"
    notes_file.write_text(notes, encoding="utf-8")
    prepend_changelog(notes)
    if UNRELEASED.exists():
        UNRELEASED.write_text("", encoding="utf-8")
    z = build_zip(version, mods)
    print(f"zip    : {z} ({z.stat().st_size / 1e6:.1f} Mo)")
    print(f"notes  : {notes_file}")


# ------------------------------------------------------------------------ packwiz

PACK = ROOT / "pack"
CLIENT_ONLY = ROOT / "tools" / "client-only.txt"
CACHE = DIST / "cache"
BOOTSTRAP = CACHE / "packwiz-installer-bootstrap.jar"
REPO = "Kyolomnstr/eternal-craft"
PACK_URL = f"https://raw.githubusercontent.com/{REPO}/main/pack/pack.toml"
PACKWIZ_AUTHOR = "Kyolomnstr"
FORGE_INSTALLER_URL = (
    "https://maven.minecraftforge.net/net/minecraftforge/forge/"
    "{mc}-{forge}/forge-{mc}-{forge}-installer.jar"
)

# Fichiers jamais publies : donnees personnelles, caches, mods retires.
PACK_EXCLUDE = [
    "config/spark/activity.json",
    "config/toughasnails",
    "config/colonyweb-common.toml",
    "config/craftedcore/cache",
    "config/voicechat/username-cache.json",
    "config/voicechat/player-volumes.properties",
    "config/resourceful-config-web.json",
    "config/cyclopscore-common.toml",  # contient un identifiant d'analytics unique
    "tacz/tacz_default_gun",
    "tacz/.export-state.json",
    "tacz/ChaosCraft's Apocalyptic Arsenal",  # pack d'armes de LR Tactical / Apocalyptic Arsenal (retires)
]


def toml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def client_only() -> set[str]:
    if not CLIENT_ONLY.exists():
        return set()
    out = set()
    for line in CLIENT_ONLY.read_text(encoding="utf-8").splitlines():
        slug = line.split("#", 1)[0].strip()
        if slug:
            out.add(slug)
    return out


def pack_excluded(rel: str) -> bool:
    return prive(rel) or any(rel == e or rel.startswith(e + "/") for e in PACK_EXCLUDE)


def modrinth_lookup(jar: Path) -> dict:
    """Retrouve un jar sur Modrinth par son sha1 (requete en lecture seule)."""
    import urllib.request

    req = urllib.request.Request(
        f"https://api.modrinth.com/v2/version_file/{sha1(jar)}?algorithm=sha1",
        headers={"User-Agent": "eternal-craft-pack-tool"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        v = json.load(r)
    f = next(x for x in v["files"] if x["hashes"]["sha1"] == sha1(jar))
    return {"mod-id": v["project_id"], "version": v["id"], "url": f["url"], "sha512": f["hashes"]["sha512"]}


def modrinth_bulk(sha1s: list[str]) -> dict[str, dict]:
    """sha1 -> fichier Modrinth identique (requete en lecture seule)."""
    import urllib.request

    if not sha1s:
        return {}
    req = urllib.request.Request(
        "https://api.modrinth.com/v2/version_files",
        data=json.dumps({"hashes": sha1s, "algorithm": "sha1"}).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "eternal-craft-pack-tool"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.load(r)
    out = {}
    for h, v in res.items():
        f = next((x for x in v["files"] if x["hashes"]["sha1"] == h), None)
        if f:
            out[h] = {"mod-id": v["project_id"], "version": v["id"], "url": f["url"], "sha512": f["hashes"]["sha512"]}
    return out


def pw_toml(name: str, filename: str, side: str, download: dict, update: dict) -> str:
    lines = [f"name = {toml_str(name)}", f"filename = {toml_str(filename)}", f"side = {toml_str(side)}", "", "[download]"]
    for k in ("url", "hash-format", "hash", "mode"):
        if download.get(k):
            lines.append(f"{k} = {toml_str(download[k])}")
    for src, vals in update.items():
        lines += ["", f"[update.{src}]"]
        for k, v in vals.items():
            lines.append(f"{k} = {v}" if isinstance(v, int) else f"{k} = {toml_str(str(v))}")
    return "\n".join(lines) + "\n"


# Serveur ajoute a la liste multijoueur des joueurs (servers.dat, installe une seule fois :
# preserve = true dans index.toml, pour ne jamais ecraser les serveurs ajoutes par le joueur).
SERVER_NAME = "Eternal Craft"
SERVER_IP = "82.66.213.1"
# Fichiers installes seulement s'ils n'existent pas encore chez le joueur.
PACK_PRESERVE = {"servers.dat"}


def servers_dat() -> bytes:
    """NBT non compresse : {servers:[{name, ip, acceptTextures:1b}]}."""
    import struct

    def s(b: str) -> bytes:
        e = b.encode("utf-8")
        return struct.pack(">H", len(e)) + e

    entry = (
        b"\x08" + s("name") + s(SERVER_NAME)
        + b"\x08" + s("ip") + s(SERVER_IP)
        + b"\x01" + s("acceptTextures") + b"\x01"
        + b"\x00"
    )
    return b"\x0a" + s("") + b"\x09" + s("servers") + b"\x0a" + struct.pack(">i", 1) + entry + b"\x00"


def cmd_pack(version: str):
    """Regenere pack/ (format packwiz) depuis minecraft/mods et les configs."""
    import shutil

    version = version.removeprefix("v")
    if PACK.exists():
        shutil.rmtree(PACK)
    (PACK / "mods").mkdir(parents=True)
    clients = client_only()
    by_file = {}
    for f in INDEX.glob("*.pw.toml"):
        data = tomllib.loads(f.read_text(encoding="utf-8"))
        by_file[data["filename"]] = (f.name.removesuffix(".pw.toml"), data)

    # Fichiers CurseForge aussi publies sur Modrinth (meme sha1) : telecharges depuis
    # Modrinth, ce qui evite les mods dont CurseForge bloque le telechargement automatique.
    cf_hashes = [d.get("download", {}).get("hash") for _, d in by_file.values() if "curseforge" in d.get("update", {})]
    on_modrinth = modrinth_bulk([h for h in cf_hashes if h])

    missing, n_client, n_mr = [], 0, 0
    for jar in sorted(MODS.glob("*.jar"), key=lambda p: p.name.lower()):
        if jar.name in by_file:
            slug, data = by_file[jar.name]
            dl = data.get("download", {})
            upd = data.get("update", {})
            name = data.get("name", jar.stem)
            if "curseforge" in upd:
                update = {"curseforge": {"file-id": int(upd["curseforge"]["file-id"]), "project-id": int(upd["curseforge"]["project-id"])}}
                mr = on_modrinth.get(dl["hash"])
                if mr:
                    download = {"url": mr["url"], "hash-format": "sha512", "hash": mr["sha512"]}
                    update["modrinth"] = {"mod-id": mr["mod-id"], "version": mr["version"]}
                    n_mr += 1
                else:
                    download = {"hash-format": dl["hash-format"], "hash": dl["hash"], "mode": "metadata:curseforge"}
            elif "modrinth" in upd:
                download = {"url": dl["url"], "hash-format": dl["hash-format"], "hash": dl["hash"]}
                update = {"modrinth": {"mod-id": upd["modrinth"]["mod-id"], "version": upd["modrinth"]["version"]}}
            else:
                missing.append(jar.name)
                continue
        else:
            try:
                mr = modrinth_lookup(jar)
            except Exception:
                missing.append(jar.name)
                continue
            slug = jar.stem.lower().replace("+", "-")
            name = jar.stem
            download = {"url": mr["url"], "hash-format": "sha512", "hash": mr["sha512"]}
            update = {"modrinth": {"mod-id": mr["mod-id"], "version": mr["version"]}}
        side = "client" if slug in clients else "both"
        n_client += side == "client"
        (PACK / "mods" / f"{slug}.pw.toml").write_text(pw_toml(name, jar.name, side, download, update), encoding="utf-8", newline="\n")

    # Better Compatibility Checker : nom et version du pack affiches et compares client/serveur.
    bcc = MC / "config" / "bcc-common.toml"
    if bcc.is_file():
        import re

        text = bcc.read_bytes().decode("utf-8")
        text = re.sub(r'modpackName = "[^"]*"', f'modpackName = "{PACK_NAME}"', text)
        text = re.sub(r'modpackVersion = "[^"]*"', f'modpackVersion = "{version}"', text)
        bcc.write_bytes(text.encode("utf-8"))

    for d in OVERRIDE_DIRS:
        base = MC / d
        if not base.is_dir():
            continue
        for f in sorted(base.rglob("*")):
            rel = f.relative_to(MC).as_posix()
            if f.is_file() and not pack_excluded(rel):
                dest = PACK / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(f, dest)
    (PACK / "servers.dat").write_bytes(servers_dat())

    (PACK / ".packwizignore").write_text(
        "# Fichiers du dossier pack/ qui ne doivent pas etre installes chez les joueurs\n.packwizignore\n", encoding="utf-8", newline="\n"
    )
    files = []
    for f in sorted(PACK.rglob("*"), key=lambda p: p.relative_to(PACK).as_posix()):
        rel = f.relative_to(PACK).as_posix()
        if not f.is_file() or rel in ("pack.toml", "index.toml", ".packwizignore"):
            continue
        entry = f"[[files]]\nfile = {toml_str(rel)}\nhash = {toml_str(sha256_bytes(f.read_bytes()))}\n"
        if rel.startswith("mods/") and rel.endswith(".pw.toml"):
            entry += "metafile = true\n"
        if rel in PACK_PRESERVE:
            entry += "preserve = true\n"
        files.append(entry)
    index = 'hash-format = "sha256"\n\n' + "\n".join(files)
    (PACK / "index.toml").write_text(index, encoding="utf-8", newline="\n")
    pack = (
        f"name = {toml_str(PACK_NAME)}\n"
        f"author = {toml_str(PACKWIZ_AUTHOR)}\n"
        f"version = {toml_str(version)}\n"
        'pack-format = "packwiz:1.1.0"\n\n'
        "[index]\n"
        'file = "index.toml"\n'
        'hash-format = "sha256"\n'
        f"hash = {toml_str(sha256_bytes(index.encode('utf-8')))}\n\n"
        "[versions]\n"
        f"forge = {toml_str(forge_version())}\n"
        f"minecraft = {toml_str(mc_version())}\n"
    )
    (PACK / "pack.toml").write_text(pack, encoding="utf-8", newline="\n")
    n_mods = len(list((PACK / "mods").glob("*.pw.toml")))
    print(f"pack/  : {n_mods} mods ({n_client} client, {n_mr} CurseForge servis par Modrinth), {len(files) - n_mods} fichiers de config")
    if missing:
        print("NON AJOUTES (sur aucune plateforme) :", ", ".join(missing))
    return missing


# --------------------------------------------------------------- zips de depart

def need_bootstrap() -> Path:
    if not BOOTSTRAP.is_file():
        raise SystemExit(
            f"Il manque {BOOTSTRAP}.\n"
            "Telecharge packwiz-installer-bootstrap.jar depuis "
            "https://github.com/packwiz/packwiz-installer-bootstrap/releases et place-le la."
        )
    return BOOTSTRAP


CLIENT_JVM_ARGS = "-XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=130 -XX:+UnlockExperimentalVMOptions -XX:+DisableExplicitGC -XX:G1NewSizePercent=28 -XX:G1MaxNewSizePercent=40 -XX:G1HeapRegionSize=16M -XX:G1ReservePercent=20 -XX:G1MixedGCCountTarget=3 -XX:InitiatingHeapOccupancyPercent=15 -XX:G1MixedGCLiveThresholdPercent=90 -XX:SurvivorRatio=32 -XX:MaxTenuringThreshold=1 -XX:+PerfDisableSharedMem -XX:+UseStringDeduplication"


def client_instance_cfg() -> str:
    return "\n".join([
        "[General]",
        "ConfigVersion=1.3",
        "InstanceType=OneSix",
        f"name={PACK_NAME}",
        "iconKey=eternal_craft",
        "OverrideMemory=true",
        "MinMemAlloc=2048",
        "MaxMemAlloc=8192",
        # Arguments Java 17 conseilles (G1, pauses courtes) ; repris dans le changelog 0.6.0.
        "OverrideJavaArgs=true",
        f"JvmArgs={CLIENT_JVM_ARGS}",
        "OverrideCommands=true",
        # Format QSettings : valeur entre guillemets, guillemets internes echappes, sinon
        # Prism lit `$INST_JAVA-jar ...` (guillemets perdus) et la commande echoue.
        f'PreLaunchCommand="\\"$INST_JAVA\\" -jar packwiz-installer-bootstrap.jar {PACK_URL}"',
        "",
    ])


def mmc_pack() -> str:
    return json.dumps({
        "components": [
            {"uid": "net.minecraft", "version": mc_version(), "important": True},
            {"uid": "net.minecraftforge", "version": forge_version()},
        ],
        "formatVersion": 1,
    }, indent=4) + "\n"


def build_client_zip(version: str) -> Path:
    out = DIST / f"EternalCraft-client-{version}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr("instance.cfg", client_instance_cfg())
        z.writestr("mmc-pack.json", mmc_pack())
        if (MC / "icon.png").is_file():
            z.write(MC / "icon.png", "eternal_craft.png")
        z.write(need_bootstrap(), "minecraft/packwiz-installer-bootstrap.jar")
        # Reglages conseilles (rendu 8 avec les shaders, simulation 6) ; le reste reste par defaut.
        z.writestr("minecraft/options.txt", "renderDistance:8\nsimulationDistance:6\nentityShadows:false\n")
    return out


SERVER_FILES = ROOT / "tools" / "server"


def build_server_zip(version: str) -> Path:
    out = DIST / f"EternalCraft-server-{version}.zip"
    root = f"EternalCraft-server-{version}/"
    subst = {
        "{{MC}}": mc_version(),
        "{{FORGE}}": forge_version(),
        "{{PACK_URL}}": PACK_URL,
        "{{FORGE_URL}}": FORGE_INSTALLER_URL.format(mc=mc_version(), forge=forge_version()),
        "{{VERSION}}": version,
    }
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(SERVER_FILES.iterdir()):
            text = f.read_text(encoding="utf-8")
            for k, v in subst.items():
                text = text.replace(k, v)
            nl = "\r\n" if f.suffix in (".bat", ".txt") else "\n"
            info = zipfile.ZipInfo(root + f.name, date_time=dt.datetime.now().timetuple()[:6])
            info.compress_type = zipfile.ZIP_DEFLATED
            if f.suffix == ".sh":
                info.external_attr = 0o755 << 16
            z.writestr(info, text.replace("\r\n", "\n").replace("\n", nl))
        z.write(need_bootstrap(), root + "packwiz-installer-bootstrap.jar")
    return out


def cmd_starters(version: str):
    version = version.removeprefix("v")
    DIST.mkdir(exist_ok=True)
    for z in (build_client_zip(version), build_server_zip(version)):
        print(f"zip    : {z} ({z.stat().st_size / 1e3:.0f} Ko)")


def cmd_release_notes(version: str):
    """Notes de version + CHANGELOG.md (sans construire l'ancien zip CurseForge)."""
    version = version.removeprefix("v")
    mods = cmd_lock()
    notes = build_notes(version, mods, previous_tag())
    DIST.mkdir(exist_ok=True)
    notes_file = DIST / f"release-notes-{version}.md"
    notes_file.write_text(notes, encoding="utf-8")
    prepend_changelog(notes)
    if UNRELEASED.exists():
        UNRELEASED.write_text("", encoding="utf-8")
    print(f"notes  : {notes_file}")


def main(argv: list[str]):
    if len(argv) >= 1 and argv[0] == "lock":
        cmd_lock()
    elif len(argv) >= 2 and argv[0] == "build":
        cmd_build(argv[1])
    elif len(argv) >= 2 and argv[0] == "pack":
        cmd_pack(argv[1])
    elif len(argv) >= 2 and argv[0] == "starters":
        cmd_starters(argv[1])
    elif len(argv) >= 2 and argv[0] == "update":
        cmd_update(argv[1])
    elif len(argv) >= 2 and argv[0] == "notes":
        cmd_release_notes(argv[1])
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
