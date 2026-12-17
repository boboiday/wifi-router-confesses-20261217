"""A router's first words, delivered exactly once and without buffering."""

import os

CONFESSION = (
    "I don't die at the reveal; after your ninth rewind of the murder "
    "confession, I cut the feed to put the killer in witness protection."
)


def main() -> None:
    # One confession, no sequel: a stray newline would spoil the deadpan.
    assert "\n" not in CONFESSION and 1 <= len(CONFESSION) <= 280, (
        "the blinking box gets one breath, not a press conference"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
