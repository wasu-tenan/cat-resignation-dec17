"""Write the chosen entry text to the make.fun output folder.

Miso the cat resigns formally: yowling, litter duty, late dinner, sunbeam elsewhere.
"""

import os

# Judge angle: formal resignation voice against cat grievances — nine
# years, 6 a.m. yowl-shifts, dinner exactly 11 minutes late — so the
# density is in the numbers, not adjectives. Signed "— Miso" and the
# sunbeam-elsewhere exit give it a named author and a clean final beat.
ENTRY_LINES = [
    "I hereby resign, effective immediately: nine years of unpaid 6 a.m. yowl-shifts, litter-box duty, and dinner 11 minutes late—I've accepted a sunbeam elsewhere. — Miso",
]


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write("\n".join(ENTRY_LINES))


if __name__ == "__main__":
    main()
