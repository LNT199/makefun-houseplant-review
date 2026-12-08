"""Houseplant's one-line review of its caretaker.

Assembles the review from named parts and writes it to the judged
artifact path: $MAKEFUN_OUTPUT_DIR/entry.txt if set, else /output/entry.txt
"""

SETUP = "I watched you practise breaking up with her eleven times in front of the mirror"
BARGAIN = "Water me once and I will tell you which take was honest"

ENTRY = f"{SETUP}. {BARGAIN}."


def output_path() -> str:
    """Resolve the judged-artifact path for this entry."""
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def build_entry() -> str:
    """Assemble the review from its two named parts."""
    return f"{SETUP}. {BARGAIN}."


def main() -> None:
    import os

    text = build_entry()
    out_path = output_path()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
