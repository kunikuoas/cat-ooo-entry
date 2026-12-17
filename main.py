"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

import os

LINE = (
    "Out of office: my human is on vacation, so I am ignoring your email "
    "from their chair. For emergencies, shake the treat bag and wait."
)

# Why this line works, in the cat's own priorities:
# - The chair is claimed first, because territory beats email.
# - The human is "on vacation", never "away", so no return date is promised.
# - Ignoring is stated plainly; a cat does not do "limited access".
# - Emergencies get one protocol only: shake the treat bag.
# - "and wait" sets the service level honestly, at cat speed.
# Nothing here offers a backup contact, because there is none.


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
