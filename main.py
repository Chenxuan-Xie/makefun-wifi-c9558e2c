"""One-word Wi-Fi speed entry.

Format: one word, then a note of at most eight words.
Writes to /output/entry.txt, falling back to ./output/entry.txt locally.
"""
import os

WORD = "Prehistoric"
NOTE = "My carrier pigeon just lapped the loading spinner."
ENTRY = f"{WORD}. {NOTE}"


def main() -> None:
    assert len(ENTRY) <= 180, len(ENTRY)
    assert len(NOTE) <= 100, len(NOTE)
    assert len(NOTE.split()) <= 8, NOTE.split()
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            print(f"wrote {len(ENTRY)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
