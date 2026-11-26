"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Deterministic: no time, no randomness, no network.
"""

import os

ENTRY = (
    "You have read so many of these that the words must blur by now — "
    "one thank-you after another, each asking you to feel something. "
    "This one asks nothing. It only wants you to know that somewhere, "
    "while you read, rain is falling on a roof that does not leak, "
    "a pot of rice is steaming, and a dog is asleep with its chin on "
    "someone's shoe. The world is still going on, quietly, and it is "
    "fine. You can put this down now. The rest will wait. It was never "
    "in a hurry — only glad you stopped to read."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
