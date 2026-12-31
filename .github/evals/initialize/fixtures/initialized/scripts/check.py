import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def comment_hits():
    hits = []
    for path in sorted(ROOT.rglob("*.py")):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(".agents/"):
            continue
        for number, line in enumerate(path.read_text().splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("#") and not stripped.startswith("#!"):
                hits.append(f"{rel}:{number} Remove the comment.")
    return hits


def main():
    hits = comment_hits()
    if hits:
        print("No code comments.")
        for hit in hits:
            print(hit)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
