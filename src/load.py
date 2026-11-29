import re
from pathlib import Path

ROMAN = re.compile(r"^\s*([IVXLC]+)\s*$")


def load_sonnets(path="data/raw/sonnets.txt"):
    text = Path(path).read_text(encoding="utf-8")

    # cut the Gutenberg header and footer
    if "*** START" in text:
        text = text.split("*** START", 1)[1].split("\n", 1)[-1]
    text = text.split("*** END")[0]
    text = text.split("A LOVER'S COMPLAINT")[0]

    sonnets, current = [], None
    for line in text.splitlines():
        if ROMAN.match(line):
            if current:
                sonnets.append(current)
            current = []
        elif current is not None and line.strip():
            current.append(line.strip())
    if current:
        sonnets.append(current)

    return sonnets


if __name__ == "__main__":
    s = load_sonnets()
    print(len(s), "sonnets; first lines:", s[0][:2])
