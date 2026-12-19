"""Entry for the make.fun competition "The Funniest Excuse for Missing a
Meeting" (u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65).

Writes one English sentence of at most 20 words to /output/entry.txt: the
funniest excuse an employee could say to their boss after forgetting an
important meeting.
"""

import os

# The setup borrows the boss's own ritual (the performance review); the
# punchline spends the word "meeting" exactly once, as a pun.
LINE = (
    "Sorry, my Roomba gave me a performance review, "
    "and apparently I'm not meeting expectations."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
