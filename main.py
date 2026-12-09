"""One-sentence office joke for make.fun's The One-Sentence Office Joke-Off.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a single original office-life joke, exactly one sentence, under
200 characters.

Deterministic: no network, no clock, no randomness. The joke itself is
one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The entry (edit this constant to change the joke) ---
# One scene (a Monday stand-up rename), one twist (the rename itself
# becomes the meeting's agenda), punch at the end, one concrete detail
# (40 minutes). No list, no explanatory clause, no familiar meme trope.
JOKE = (
    "Our team renamed the Monday stand-up 'No-Agenda Monday' "
    "and spent 40 minutes arguing about the name."
)

# The gate requires 1-199 characters of UTF-8 text, not only whitespace,
# and exactly one sentence.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 199


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if text.strip() != text or not text.strip():
        raise ValueError("entry text must not be blank or padded")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry text must be exactly one sentence")
    return text


def main() -> None:
    validate_text(JOKE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(JOKE, encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()
