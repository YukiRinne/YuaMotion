"""Provision the portable runtime from exact upstream archives, in a staging folder."""

import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import tarfile
import tempfile
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from zipfile import ZipFile

from toolkit import ROOT, R, EDITOR, MCP, NODE, verify_entries

LOCK = ROOT / "tools" / "upstream-lock.json"
BOOT_PYTHON = ROOT / "bootstrap" / "python"
RUNTIME_MANIFEST = "YuaMotion-runtime.sha256"
HOSTS = {
    "www.python.org", "nodejs.org", "registry.npmjs.org", "files.pythonhosted.org",
    "github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com",
}


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def public_url(url):
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.netloc not in HOSTS:
        raise ValueError(f"Unexpected download host: {parts.netloc}")


def fetch(item, destination):
    public_url(item["url"])
    with urlopen(Request(item["url"], headers={"User-Agent": "YuaMotion-Windows"}), timeout=90) as src:
        public_url(src.geturl())
        with destination.open("xb") as out:
            total = 0
            while block := src.read(1024 * 1024):
                total += len(block)
                if total > 512 * 1024 * 1024:
                    raise ValueError("Upstream archive exceeds the size limit")
                out.write(block)
    if sha(destination) != item["sha256"]:
        raise ValueError(f"SHA-256 mismatch: {item['name']}")


def relative(name):
    if not name or "\\" in name or ":" in name:
        raise ValueError(f"Unsafe archive path: {name!r}")
    path = PurePosixPath(name)
    if path.is_absolute() or not path.parts or any(p == ".." for p in path.parts):
        raise ValueError(f"Unsafe archive path: {name!r}")
    if any(p.endswith((".", " ")) for p in path.parts):
        raise ValueError(f"Unsafe Windows archive path: {name!r}")
    return path.parts


def write(dst, parts, source):
    file = dst.joinpath(*parts)
    if not file.resolve().is_relative_to(dst.resolve()) or getattr(os.path, "isreserved", lambda p: p.is_reserved())(file):
        raise ValueError(f"Unsafe extraction target: {file.name!r}")
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open("xb") as output:
        shutil.copyfileobj(source, output)


def unzip(archive, dst, kind, name):
    with ZipFile(archive) as z:
        for info in z.infolist():
            parts = relative(info.filename)
            if info.is_dir():
                continue
            if stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError(f"Archive contains a link: {info.filename}")
            if kind == "node":
                if parts[0] != name.removesuffix(".zip") or parts[1:] not in {
                    ("node.exe",), ("LICENSE",),
                }:
                    continue
                parts = parts[1:]
            elif kind == "editor" and parts[:2] != ("lib", "app"):
                continue
            elif kind == "wheel" and parts[0].endswith(".data"):
                if parts[1:2] == ("scripts",):
                    continue  # No global or wheel entry points are installed.
                if parts[1:2] not in {("purelib",), ("platlib",)}:
                    raise ValueError(f"Unexpected wheel data layout: {info.filename}")
                parts = parts[2:]
            with z.open(info) as source:
                write(dst, parts, source)


def untar_mcp(archive, dst):
    with tarfile.open(archive, "r:gz") as tar:
        for member in tar:
            parts = relative(member.name)
            if member.isdir():
                continue
            if not member.isfile() or parts[0] != "package" or len(parts) < 2:
                raise ValueError(f"Unexpected npm archive member: {member.name}")
            with tar.extractfile(member) as source:
                write(dst, parts[1:], source)


def provision():
    if sys.platform != "win32" or sys.maxsize < 2**32:
        raise ValueError("Windows x64 is required")
    verified = verify_entries(ROOT / "SHA256SUMS.txt")
    if LOCK not in verified or BOOT_PYTHON / "python.exe" not in verified:
        raise ValueError("This is not a verified YuaMotion portable archive")
    if R.exists():
        raise ValueError("Existing runtime will not be overwritten. Use a fresh extraction folder.")
    lock = json.loads(LOCK.read_text(encoding="utf8"))
    with tempfile.TemporaryDirectory(prefix=".yuamotion-", dir=ROOT) as work:
        work = Path(work)
        stage = work / "runtime"
        shutil.copytree(BOOT_PYTHON, stage / "python")
        packages = stage / "python" / "Lib" / "site-packages"
        (stage / "python" / "python314._pth").write_text(
            "python314.zip\n.\nLib/site-packages\n", encoding="ascii"
        )
        download = work / "download"
        download.mkdir()
        for item in lock:
            kind, name = item["kind"], item["name"]
            if not re.fullmatch(r"[\w.+-]+", name) or not re.fullmatch(r"[a-f0-9]{64}", item["sha256"]):
                raise ValueError("Malformed artifact lock")
            if kind == "python":
                continue  # Original interpreter files are part of the published ZIP.
            print("Download + SHA-256:", name, flush=True)
            archive = download / name
            fetch(item, archive)
            if kind == "mcp":
                untar_mcp(archive, stage / "chrome-devtools-mcp")
            else:
                dst = {"node": stage / "node", "wheel": packages,
                       "editor": stage / "zipzi_tools" / "editor"}[kind]
                unzip(archive, dst, kind, name)
            archive.unlink()
        for path in (NODE, MCP, EDITOR, R / "python" / "python.exe"):
            if not (stage / path.relative_to(R)).is_file():
                raise ValueError(f"Runtime is incomplete: {path.name}")
        lines = [
            f"{sha(file)}  runtime/{file.relative_to(stage).as_posix()}\n"
            for file in sorted(stage.rglob("*")) if file.is_file()
        ]
        (stage / RUNTIME_MANIFEST).write_text("".join(lines), encoding="utf8", newline="\n")
        stage.rename(R)
    print("Portable runtime ready. Subsequent local use does not download dependencies.")


if __name__ == "__main__":
    try:
        provision()
    except (OSError, ValueError, KeyError, RuntimeError, tarfile.TarError) as exc:
        sys.exit(f"YuaMotion: {exc}")
