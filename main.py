"""Entry for make.fun 'The Friday Ship Lie-Off'.

Writes one line to /output/entry.txt: the most convincing lie a
developer tells themselves right before shipping on a Friday. Nobody
uses the feature on weekends anyway, and if they do, that is a Monday
problem wearing a Friday costume. Gate: UTF-8, 1 to 140 characters.
"""

import os

LINE = (
    "Nobody uses that feature on weekends anyway, and if they do, "
    "that's a Monday problem wearing a Friday costume."
)
# The contest gate refuses anything outside 1..140 characters.
assert 1 <= len(LINE) <= 140, len(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
