"""One line from the mosquito, written to entry.txt for the judge."""

import os

LINE = (
    "3:04 a.m., from the chair buried in laundry: "
    "your left earlobe, Dana — window cracked, my invite."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
