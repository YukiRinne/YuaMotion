"""Build the public Windows ZIP without repackaging third-party runtime downloads."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile
import hashlib

from build_release import FILES, NAME, ROOT, inventory
import sys

sys.path.insert(0, str(ROOT))
from bootstrap_runtime import fetch, unzip


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    original = json.loads((ROOT / "tools/upstream-lock.json").read_text(encoding="utf8"))
    python = [item for item in original if item["kind"] == "python"]
    if len(python) != 1:
        raise ValueError("Supply exactly one locked Python embeddable ZIP")
    with TemporaryDirectory(dir=out) as work:
        work = Path(work)
        upstream = work / python[0]["name"]
        fetch(python[0], upstream)
        boot = work / "python"
        unzip(upstream, boot, "python", python[0]["name"])
        if not all((boot / n).is_file() for n in ("python.exe", "python314._pth", "LICENSE.txt")):
            raise ValueError("The downloaded Python package is incomplete")
        public_files = (
            *FILES, "bootstrap_runtime.py", "tools/upstream-lock.json",
            "tools/build_portable.py", "tests/test_bootstrap.py",
        )
        items = {name: ROOT / name for name in public_files}
        items.update({
            f"bootstrap/python/{path.relative_to(boot).as_posix()}": path
            for path in boot.rglob("*") if path.is_file()
        })
        manifest = inventory(items).encode("utf8")
        archive_name = NAME + ".zip"
        archive = work / archive_name
        with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=5) as z:
            for name, path in sorted(items.items()):
                z.write(path, f"{NAME}/{name}")
            z.writestr(f"{NAME}/SHA256SUMS.txt", manifest)
        with ZipFile(archive) as z:
            if len(z.namelist()) != len(items) + 1:
                raise ValueError("Unexpected archive entry count")
            for line in manifest.decode().splitlines():
                digest, name = line.split("  ", 1)
                with z.open(f"{NAME}/{name}") as entry:
                    if hashlib.file_digest(entry, "sha256").hexdigest() != digest:
                        raise ValueError(f"Archive integrity failure: {name}")
        with archive.open("rb") as file:
            digest = hashlib.file_digest(file, "sha256").hexdigest()
        archive.replace(out / archive_name)
        (out / (archive_name + ".sha256")).write_text(
            f"{digest}  {archive_name}\n", encoding="ascii", newline="\n"
        )
        print(f"{out / archive_name}\nSHA-256 {digest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    build(parser.parse_args().out.resolve())
