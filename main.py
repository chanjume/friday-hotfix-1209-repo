"""Friday 5 PM hotfix: the sharpest one-line commit message.

Writes exactly one commit subject line to /output/entry.txt.
The line names what broke (an off-by-one that double-charged users),
that it is fixed (the deploy was rolled back), and carries the hour
itself (17:02) as the wit -- no filler, no ticket noise, no exclamation.
"""

import os

MESSAGE = "hotfix: off-by-one double-charged 41,209 users at 17:02; deploy rolled back"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
