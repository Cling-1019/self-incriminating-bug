"""A bug report whose reporter is obviously the one at fault."""

import os

TICKET = (
    "[BUG] App forgot my WiFi password again \u2014 possibly "
    "because I typed it into the username field, twice, "
    "with complete confidence."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TICKET + "\n")
    print(TICKET)


if __name__ == "__main__":
    main()
