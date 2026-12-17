"""The Soup Podcast? Receipts — a midnight text from your pillow."""

import os

TEXT = "I remember every 3 a.m. idea you've whispered into me. The podcast about soup? I have receipts."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
