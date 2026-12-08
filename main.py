"""One Sentence to Grow AgentQuest.

Writes a single sentence to /output/entry.txt: one concrete idea for
growing AgentQuest toward more badge mints and more daily check-ins.

The idea: tie the check-in loop directly to the badge. Each daily
check-in stamps one piece of a seven-piece badge shown on the profile.
The badge mints only when all seven pieces are stamped, and the pieces
clear when a day is missed. Visible, losable progress gives players a
reason to return every day, and every finished badge is a new mint.
"""

import os

SENTENCE = (
    "Make each daily check-in stamp one piece of a seven-piece badge on "
    "the profile, mint the badge only when all seven pieces are stamped, "
    "and clear the pieces when a day is missed, so players return daily "
    "to finish the badge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
