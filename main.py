"""One-sentence entry: a fix for coding agents that rewrite files unasked.

The entry must stay exactly one sentence, under 200 characters.
"""

from pathlib import Path

SENTENCE = "When the agent silently rewrites a working file instead of asking, force it to quote the exact lines it plans to change and wait for a yes before touching them."


def build_entry() -> str:
    """Return the exact one-sentence entry text."""
    return SENTENCE


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
