"""Build a Windows kit from an audited runtime without copying workspace files."""

import argparse
import hashlib
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
NAME = "YuaMotion-Windows-x64"
# Only these files may accompany the pinned runtime into a public archive.
FILES = (
    "README.md",
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
    "AGENTS.md",
    "toolkit.py",
    "安装工作流.cmd",
    "环境检测.cmd",
    "启动Zipzi.cmd",
    "docs/guide.md",
    "docs/release.md",
    "tools/build_release.py",
    "tools/runtime.sha256",
    "tests/test_toolkit.py",
    "yua-motion/SKILL.md",
    "yua-motion/agents/openai.yaml",
    "yua-motion/references/environment.md",
    "yua-motion/references/animation.md",
    "yua-motion/references/checks.md",
    "yua-motion/references/flow-mcp.md",
    "yua-motion/references/separation.md",
    "yua-motion/scripts/run.py",
    "yua-motion/scripts/workdir.py",
    "yua-motion/scripts/setup.ps1",
    "yua-motion/scripts/runtime_setup.py",
    "yua-motion/scripts/upstream-lock.json",
    "yua-motion/scripts/inspect_psd.py",
    "yua-motion/scripts/motion_lab.py",
    "yua-motion/scripts/reference.py",
    "yua-motion/scripts/inspect_rig.py",
    "yua-motion/scripts/check_loop.py",
    "yua-motion/scripts/render_loop.py",
)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def inventory(paths):
    return "".join(f"{digest(paths[name])}  {name}\n" for name in sorted(paths))


def build(runtime, out):
    sys.path.insert(0, str(ROOT / "yua-motion/scripts"))
    from workdir import scratch_directory

    runtime = runtime.resolve(strict=True)
    items = {}
    for f in runtime.rglob("*"):
        relative = f.relative_to(runtime)
        if "__pycache__" in relative.parts or f.suffix == ".pyc":
            continue
        if f.is_symlink() or not f.resolve().is_relative_to(runtime):
            raise ValueError(f"不接受外部链接 {relative}")
        if f.is_file():
            items["runtime/" + relative.as_posix()] = f
    manifest = inventory(items)
    fingerprint = hashlib.sha256(manifest.encode()).hexdigest()
    if fingerprint != (ROOT / "tools/runtime.sha256").read_text().strip():
        raise ValueError(
            f"运行环境与已核对版本不一致，停止打包。当前摘要 {fingerprint}"
        )
    source = {name: ROOT / name for name in FILES}
    manifest += inventory(source)
    out.mkdir(parents=True, exist_ok=True)
    with scratch_directory(out) as tmp:
        archive = tmp / (NAME + ".zip")
        with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=3) as z:
            for name, file in sorted((source | items).items()):
                z.write(file, f"{NAME}/{name}")
            z.writestr(f"{NAME}/SHA256SUMS.txt", manifest.encode())
        with ZipFile(archive) as z:
            for line in manifest.splitlines():
                sha, name = line.split("  ", 1)
                with z.open(f"{NAME}/{name}") as stream:
                    if hashlib.file_digest(stream, "sha256").hexdigest() != sha:
                        raise ValueError(f"归档校验失败 {name}")
        result = out / archive.name
        checksum = digest(archive)
        archive.replace(result)
        result.with_suffix(".zip.sha256").write_text(
            f"{checksum}  {result.name}\n", encoding="ascii", newline="\n"
        )
        print(f"{result}\nSHA256 {checksum}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runtime", type=Path, default=ROOT / "runtime")
    p.add_argument("--out", type=Path, default=ROOT / "dist")
    args = p.parse_args()
    build(args.runtime, args.out)
