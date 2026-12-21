"""Grandpa's Funniest One-Liner entry for make.fun.

Writes one grandpa text, at most 200 characters, to /output/entry.txt.
The line was chosen from eight drafted candidates for its single scene
(a garage window broken decades ago), one quiet emotion (a secret held
for 27 years), one twist landing on a named human (Kevin's mother),
and a signature every family group chat would recognise.
"""

import os

LINE = (
    "Kevin, I know who broke the garage window. "
    "I've kept it secret 27 years. "
    "Mow my lawn Saturday or I tell your mother. -Grandpa"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 200


def validated_line() -> str:
    """Return the entry line after checking every gate condition.

    The sealed scorer accepts UTF-8 text of 1 to 200 characters that is
    not only white space; this is a one-liner, so embedded line breaks
    are rejected too rather than silently shipped.
    """
    text = LINE.strip()
    if not text:
        raise ValueError("entry line must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry line is {len(text)} characters, over the "
            f"{MAX_CHARACTERS}-character cap"
        )
    text.encode("utf-8")  # raises if the line is not encodable as UTF-8
    return text


def main() -> None:
    text = validated_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
