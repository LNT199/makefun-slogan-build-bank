"""One-line slogan for make.fun."""

import os


ENTRY = "make.fun: Build it. Bank it."


def main():
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("Wrote entry.txt (%d characters)." % len(ENTRY))


if __name__ == "__main__":
    main()
