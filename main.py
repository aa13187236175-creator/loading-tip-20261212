#!/usr/bin/env python3
"""Entry: one loading-screen tip for everyday adult life."""

import os

LINE = (
    "Tip: adulthood is just laundry with a loading bar; press save often, "
    "hydrate your character, and never fight a boss (rent) on an empty stomach."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
