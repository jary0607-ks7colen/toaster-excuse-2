"""The Funniest One-Line Excuse Your Toaster Gave — entry.

Writes the toaster's one-line excuse to /output/entry.txt.
Built after the competition opened on 2026-12-25.
"""

import os

LINE = (
    "You've ignored my crumb tray for three years, so I cremated your "
    "toast as a memorial service and left the ashes where you'd finally look."
)


def output_path() -> str:
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> None:
    destination = output_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"the toaster has spoken: wrote {destination} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
