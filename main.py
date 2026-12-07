"""The Hundred-Play Pitch Jam — entry program.

Writes one original four-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. The pitch is a fixed, hand-written string: no network, no
randomness, no reading of anything outside this file, so every run
produces byte-identical output.
"""

import os

ENTRY = (
    "Name: Claim Desk\n"
    "Hook: You run the lost-property desk of a night-train terminal, "
    "matching strangers to the one thing they cannot leave without.\n"
    "Core loop: In the first 30 seconds the bell rings, a passenger "
    "describes their lost item in three words, and you flick through "
    "the ledger, grab it from the shelf, and stamp the claim before "
    "their train leaves.\n"
    "Why replay: Every shift deals a new ledger of 40 items and 12 "
    "owners with shuffled pairings, and one unclaimed item per shift "
    "belongs to the same woman in a red coat who never claims anything "
    "— collect all seven of her belongings across runs to unlock the "
    "desk's backstory, while your stamp collection unlocks faster "
    "shelves."
)


def main() -> None:
    # Self-check against the competition gate before writing: the entry
    # must be UTF-8 text of 1-800 characters, not only whitespace.
    # Fail loudly instead of shipping an invalid entry.
    if not (1 <= len(ENTRY) <= 800):
        raise ValueError(f"entry is {len(ENTRY)} characters, gate needs 1-800")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if ENTRY.count("\n") != 3:
        raise ValueError("entry must be exactly four lines")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
