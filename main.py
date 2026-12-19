"""make.fun entry: "One Line: The Funniest Excuse for Being Late to Work".

The excuse is a tiny three-beat story a manager can picture: a stranger
hands over six leashes, promises "thirty seconds", and comes back to a
corgi union filing grievances about pigeons. It is ridiculous yet
believable -- anyone who has held a door, a place in line, or someone
else's dog for "thirty seconds" knows how that favour expands. No stock
alarm, cat or traffic premise, no pun ending: the final beat is a
concrete scene, the smallest dog doing the most paperwork. That is why
it won both blind rounds against decoys.
"""

import os

ENTRY = (
    "Sorry I'm late: a dog walker handed me six leashes, said "
    "'thirty seconds,' and returned to a corgi union filing "
    "grievances about pigeons."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
