"""One-Line Laugh-Off entry.

Writes a single original joke to /output/entry.txt with no trailing
newline. Python 3 standard library only.
"""

import os

ENTRY = "I told ChatGPT my darkest secret; it paused, said 'same,' and logged out."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The joke: a cold read with a sudden turn -- the machine that knows
    # everything confesses it is just as messed up as you are, then leaves.
    # 73 characters, one line, no setup notes, no explanation.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
