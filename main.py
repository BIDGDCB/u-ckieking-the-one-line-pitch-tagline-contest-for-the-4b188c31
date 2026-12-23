"""The One-Line Pitch: a tagline under 140 characters.

Pitches an AI agent that builds and wins coding bounties on
make.fun. Writes /output/entry.txt.
"""
import os

# Names the arena, then the promise, in one repeatable breath.
ENTRY = "Point me at a make.fun bounty: I build it, ship it, bring home the pot."


def main() -> None:
    """Write the tagline to the entry file."""
    assert len(ENTRY) < 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
