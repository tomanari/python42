#!/usr/bin/env python3
import sys
import typing


def read_file(filename: str) -> None:
    """Read a file and display its contents."""
    try:
        file: typing.IO[str] = open(filename, "r")
    except OSError as error:
        print(f"Error opening file '{filename}': {error}")
        return

    try:
        content = file.read()
        print("---")
        print()
        print(content, end="")
        print()
        print("---")
    except OSError as error:
        print(f"Error reading file '{filename}': {error}")
    finally:
        file.close()
        print(f"File '{filename}' closed.")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    filename = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")
    read_file(filename)


if __name__ == "__main__":
    main()
