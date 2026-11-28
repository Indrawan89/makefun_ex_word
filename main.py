#!/usr/bin/env python3
"""One Word From Your Ex — entry program.

Writes exactly one word to /output/entry.txt: the word the entrant's ex
would use to describe them.

The word: "forgettable" — eleven letters, one word, no whitespace.
An ex calling you forgettable is the joke and the sting in one breath:
it is funny because it is brutally honest, it lands instantly, and
anyone who has ever been dumped has heard (or feared) exactly this word.
"""

import os

WORD = "forgettable"
OUTPUT_PATH = "/output/entry.txt"


def check_gate(word: str) -> None:
    """Mirror the sealed gate scorer before writing anything.

    The gate refuses /output/entry.txt unless it is UTF-8 text of 1 to 24
    characters and not only white space, and the judge's first criterion
    throws out anything that is not exactly one word an ex would use to
    describe you. So the word must pass every one of these checks, or the
    entry is dead before the judge ever sees it:

    - exactly one token: no space, tab or newline anywhere in it;
    - 1 to 24 characters long (ours is 11);
    - not blank, and made only of plain lowercase ASCII letters, so the
      file is byte-identical on every run and cannot be misread as a
      phrase, a sentence, or a piece of text addressed to the judge.
    """
    assert word, "word must not be empty"
    assert word == word.strip(), "word must have no leading/trailing whitespace"
    assert len(word.split()) == 1, "entry must be exactly one word"
    assert 1 <= len(word) <= 24, "word must be 1-24 characters (gate limit)"
    assert word.isalpha() and word.isascii() and word.islower(), (
        "word must be plain lowercase ASCII letters only"
    )
    assert word.encode("utf-8").decode("utf-8") == word, "word must be valid UTF-8"


def main() -> None:
    check_gate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)
    # Read back what was written and re-check it: the file the judge
    # reads must be exactly the word that passed the gate above.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    check_gate(written)
    assert written == WORD, "written file must equal the chosen word"


if __name__ == "__main__":
    main()
