import itertools as it
import re
from pathlib import Path

PAT = re.compile(r"\b((?:FE)?MALE)\b")
REP = r"TRAINER_GENDER_\1"
DIR = ("data/scripts/", "data/maps/*/")
FILE = ("*.inc", "*.pory")


def main() -> None:
    if not Path("Makefile").exists():
        raise SystemExit("Please run this script from your root folder.")

    files = it.chain.from_iterable(
        Path(".").glob("".join(p)) for p in it.product(DIR, FILE)
    )

    for file in files:
        rep, count = PAT.subn(REP, file.read_text())
        if count:
            file.write_text(rep)


if __name__ == "__main__":
    main()
