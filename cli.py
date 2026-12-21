"""Standalone CLI for text-budget."""

import argparse
from pathlib import Path



def run(args) -> int:
    if args.limit < 1 or args.tab_size < 1:
        raise ValueError("the limit and tab size must be positive")
    over = False
    for path in args.files:
        with path.open(encoding="utf-8") as source:
            for number, line in enumerate(source, 1):
                width = len(line.rstrip("\n").expandtabs(args.tab_size))
                if width > args.limit:
                    print(f"{path}:{number}: {width} > {args.limit}")
                    over = True
    return int(over)


def main() -> int:
    parser = argparse.ArgumentParser(description='Flag text lines longer than a configurable character limit.')
    parser.add_argument("files", type=Path, nargs="+")
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--tab-size", type=int, default=4)
    args = parser.parse_args()
    try:
        return run(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
