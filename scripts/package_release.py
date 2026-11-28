#!/usr/bin/env python3
"""打包发布 zip（纯标准库，无需 zip 命令）。排除 .git/.godot/缓存/中间截图。"""
import os
import sys
import time
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.environ.get("OUT_DIR", "/sdcard/Download/DSH-Go")
STAMP = time.strftime("%Y%m%d")
NAME = f"AzureArchive-Godot-复刻-{STAMP}.zip"
ZIP = os.path.join(OUT_DIR, NAME)

EXCLUDE_DIRS = {".git", ".godot", "__pycache__", "shots", ".pytest_cache", "build"}
EXCLUDE_FILES = {"last_result.json", ".DS_Store"}


def should_skip(rel: str) -> bool:
    parts = rel.split("/")
    if any(p in EXCLUDE_DIRS for p in parts[:-1]):
        return True
    if parts[0] in EXCLUDE_DIRS:
        return True
    if parts[-1] in EXCLUDE_FILES:
        return True
    return False


def tracked_files():
    """只打包 git 跟踪的文件（自动排除 .gitignore 里的第三方样本/构建产物）。"""
    import subprocess
    out = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    return [f for f in out.decode("utf-8").split("\0") if f]


def main() -> int:
    os.makedirs(OUT_DIR, exist_ok=True)
    count = 0
    total = 0
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in tracked_files():
            p = os.path.join(ROOT, rel)
            if not os.path.isfile(p) or should_skip(rel):
                continue
            try:
                zf.write(p, rel)
                count += 1
                total += os.path.getsize(p)
            except OSError as e:
                print(f"  skip {rel}: {e}")
    print(f"[package] {count} 个文件，原始大小 {total/1048576:.1f} MB")
    print(f"[package] -> {ZIP} ({os.path.getsize(ZIP)/1048576:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
