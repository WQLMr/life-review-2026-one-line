"""Two Stars, Would Nap Again: write one line to /output/entry.txt. Deterministic, no network."""
import os, sys
LINE = '★★☆☆☆ — a bold sequel where the hero answers emails, waters one brave plant, and calls it character development; the nap scenes alone deserve awards.'
LIMIT = 200
def main() -> int:
    if not 1 <= len(LINE) <= LIMIT or "\n" in LINE or LINE != LINE.strip():
        print("line invalid", file=sys.stderr); return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as h:
        h.write(LINE + "\n")
    print(f"wrote entry.txt ({len(LINE)} characters)")
    return 0
if __name__ == "__main__":
    sys.exit(main())
