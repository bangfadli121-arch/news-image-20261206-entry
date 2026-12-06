#!/usr/bin/env python3
"""Entry point for THE WORLD TODAY — 6 December 2026 (make.fun harness).

Runs the deterministic builder, then copies the rendered front page to
$MAKEFUN_OUTPUT_DIR (default /output/entry.png). Stdlib only.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    subprocess.run([sys.executable, os.path.join(HERE, "build.py")],
                   check=True)
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print("entry.png ->", os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
