"""One-sentence office joke for make.fun's The One-Sentence Office Joke-Off.

Writes a single original office-life joke (one sentence, under 200
characters) to /output/entry.txt.
"""

import os

JOKE = (
    "I asked the office plant for feedback on my presentation, "
    "and it was the only meeting all week where nobody interrupted me."
)


def main() -> None:
    # Revision: also guard against stray newlines so the entry stays one line.
    assert "\n" not in JOKE, "entry must be a single line"
    assert 1 <= len(JOKE) <= 199, "entry must be 1-199 characters"
    assert JOKE.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
