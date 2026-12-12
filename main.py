"""Write a lighthearted houseplant tip after checking its basic constraints.

The tip turns a familiar adult-life lapse into a playful joke. The entry gate
keeps it short (1–160 characters and at most 25 words) and limited to one
sentence before writing the fixed text to /output/entry.txt.
"""

from pathlib import Path

TIP = "Tip: Your houseplants are not judging you; the one you forgot since March has simply stopped believing in you."


def validate_tip(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise SystemExit("Tip must contain between 1 and 160 characters.")
    if len(text.split()) > 25:
        raise SystemExit("Tip must contain no more than 25 words.")
    sentence_endings = sum(text.count(mark) for mark in ".!?")
    if sentence_endings != 1 or text[-1] not in ".!?":
        raise SystemExit("Tip must be a single sentence ending with ., !, or ?.")


def main() -> None:
    validate_tip(TIP)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TIP.encode("utf-8"))


if __name__ == "__main__":
    main()
