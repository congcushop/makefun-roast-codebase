#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line, No Mercy: Roast Your Codebase"""
import os

TEXT = "This codebase has 14 ways to do the same thing, 13 of them deprecated, and the 14th is a comment that just says \"do not touch, it works somehow\"."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
