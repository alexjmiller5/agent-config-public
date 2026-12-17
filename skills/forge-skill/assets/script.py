#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///
"""One sentence: what it does and whether it changes anything."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--apply", action="store_true", help="make the change; without it, only show it")
    args = parser.parse_args()
    print("applied" if args.apply else "would apply")


if __name__ == "__main__":
    main()
