"""Write the competition entry: one deadline excuse, at most 120 chars.

The program is fully deterministic: it writes a single fixed line to
/output/entry.txt. The line was chosen by an internal head-to-head
tournament over 12 candidate excuses, judged against the competition's
own rubric (a real excuse a human gives, surprise, concrete detail,
sounds spoken aloud, fresh wording).
"""

import os

EXCUSE = "I finished it, then my toddler renamed the file 'poop' and emailed it to my boss's boss."


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 120, f"entry length {len(text)} is out of range"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
