"""Check the release manifest and install a newer skill bundle."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import sys
import tempfile
from urllib.request import urlopen
from zipfile import ZipFile

NAME = "tc-design-icon-dwt"
SOURCE = "https://raw.githubusercontent.com/Davidli9596/tc-design-icon-dwt/main/"
MAX_SIZE = 8_000_000


def version(text):
    value = text.strip()
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", value):
        raise ValueError("Expected MAJOR.MINOR.PATCH")
    return tuple(map(int, value.split(".")))


def fetch(name, limit):
    with urlopen(SOURCE + name, timeout=5) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Update exceeds size limit")
    return data


def unpack(data, stage, target_version):
    with ZipFile(io.BytesIO(data)) as archive:
        entries = archive.infolist()
        if len(entries) > 100 or sum(e.file_size for e in entries) > MAX_SIZE:
            raise ValueError("Unexpected bundle size")
        seen = set()
        for entry in entries:
            path = PurePosixPath(entry.filename)
            parts = path.parts
            if entry.is_dir() or len(parts) < 2 or parts[0] != NAME or ".." in parts or "\\" in entry.filename:
                raise ValueError("Invalid bundle path")
            rel = PurePosixPath(*parts[1:])
            if rel in seen or not (
                str(rel) in {"SKILL.md", "VERSION", "update.py"}
                or (rel.parts[0] == "assets" and rel.suffix == ".svg")
            ):
                raise ValueError("Unexpected bundle file")
            seen.add(rel)
            output = stage / rel
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(archive.read(entry))
    if version((stage / "VERSION").read_text()) != target_version:
        raise ValueError("Bundle version differs from manifest")
    skill = (stage / "SKILL.md").read_text()
    if not skill.startswith("---\nname: " + NAME + "\n") or not (stage / "update.py").is_file():
        raise ValueError("Incomplete skill bundle")
    for link in re.findall(r"\]\((assets/[^)]+)\)", skill):
        if not (stage / link).is_file():
            raise ValueError("Missing referenced SVG")


def update(root):
    local = version((root / "VERSION").read_text())
    manifest = json.loads(fetch("release-v3.json", 4096))
    release = manifest["version"]
    newest = version(release)
    if newest <= local:
        print("Skill is up to date")
        return
    if (root / ".git").exists():
        raise ValueError("Run updates from an installed skill, outside the Git checkout")
    package = fetch(f"{NAME}-{release}.zip", MAX_SIZE)
    if hashlib.sha256(package).hexdigest() != manifest["sha256"]:
        raise ValueError("Bundle checksum mismatch")

    with tempfile.TemporaryDirectory(prefix=f".{NAME}-", dir=root.parent) as temp:
        stage = Path(temp) / "new"
        stage.mkdir()
        unpack(package, stage, newest)
        lock = root.parent / f".{NAME}.update-lock"
        lock.mkdir()
        try:
            if newest <= version((root / "VERSION").read_text()):
                print("Skill has already been updated")
                return
            backup = root.parent / f".{NAME}.update-backup"
            if backup.exists():
                raise ValueError("A previous update backup needs attention")
            root.rename(backup)
            try:
                stage.rename(root)
            except BaseException:
                backup.rename(root)
                raise
            shutil.rmtree(backup)
        finally:
            lock.rmdir()
    print(f"Updated to {release}; reload SKILL.md")


if __name__ == "__main__":
    try:
        update(Path(__file__).resolve().parent)
    except Exception as exc:
        print(f"Skill update unavailable: {exc}", file=sys.stderr)
        sys.exit(1)
