#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to /output/entry.txt.

Candidates considered:
- App deleted all my photos after I tapped Delete All My Photos
- Login rejects my password every time I type my cat's name instead
- My alarm never rang at 7 because I set it for 7 p.m.
- Photos came out black since I covered the camera so it couldn't see me
- It keeps locking me out since I changed my password to something I'll never guess

The microphone line wins: the complaint is exactly the outcome the
reporter engineered, so the blunder is unmistakable in one breath and
needs no tech knowledge to land.
"""

import os

LINE = "App records only silence since I taped over the microphone so it couldn't hear me"


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
