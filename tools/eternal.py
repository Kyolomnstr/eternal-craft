"""Outils de release du modpack Eternal Craft.

Usage (depuis la racine de l'instance Prism) :
    python tools/eternal.py lock               # met a jour modlist.json depuis minecraft/mods
    python tools/eternal.py build 0.2.0        # zip Prism + notes de version + CHANGELOG.md

Le zip produit est au format CurseForge (manifest.json + overrides/), que
Prism Launcher importe directement : Ajouter une instance > Importer > zip.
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
]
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


def excluded(rel: str) -> bool:
    return any(rel == e or rel.startswith(e + "/") for e in OVERRIDE_EXCLUDE)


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


def main(argv: list[str]):
    if len(argv) >= 1 and argv[0] == "lock":
        cmd_lock()
    elif len(argv) >= 2 and argv[0] == "build":
        cmd_build(argv[1])
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
