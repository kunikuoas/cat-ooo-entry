"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

import os

LINE = (
    "Out of office: my human is on vacation, so I am ignoring your email "
    "from their chair. For emergencies, shake the treat bag and wait."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
