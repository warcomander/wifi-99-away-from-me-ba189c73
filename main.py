"""The router counts the rooms. Draft entry program."""

import os

ROOMS = ["kitchen", "bedroom", "bathroom", "balcony", "hallway"]
EXCUSE = (
    "I cut it at 99%: the final megabyte was a map of every room "
    "you've carried the laptop to, away from me. I counted."
)


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def counted_rooms():
    # Every room the laptop wandered to, tallied by the router
    # that stayed plugged in by the wall, blinking.
    tally = {}
    for room in ROOMS:
        tally[room] = tally.get(room, 0) + 1
    return sum(tally.values())


def main():
    assert counted_rooms() == len(ROOMS)
    assert 1 <= len(EXCUSE) <= 180 and "\n" not in EXCUSE
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
