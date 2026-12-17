"""Write one short text to the boss after waking up two hours late.

The message is framed as a real panicked text (apology, just woke up,
on my way now) with one original, boss-specific joke in the middle:
the sender's body filed for PTO without telling them, backdated.
It is 24 words, safely under the 25-word cap under either reading
("25 words max" / "under 25 words"), and well under the 180-char gate.
"""

import os

MESSAGE = (
    "Sorry, just woke up two hours late. My body filed for PTO without "
    "telling me, effective immediately, backdated two hours. On my way now."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
