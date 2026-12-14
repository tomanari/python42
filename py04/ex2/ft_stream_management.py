#!/usr/bin/env python3
import sys
import typing


def read_file(filename: str) -> typing.Optional[str]:
    """Read a file and return its contents."""
    try:
        file: typing.IO[str] = open(filename, "r")
    except OSError as error:
        sys.stderr.write(
            f"[STDERR] Error opening file '{filename}': {error}\n"
        )
        return None

    try:
        content = file.read()
    except OSError as error:
        sys.stderr.write(
            f"[STDERR] Error reading file '{filename}': {error}\n"
        )
        return None
    finally:
        file.close()
        print(f"File '{filename}' closed.")

    return content


def transform_data(content: str) -> str:
    """Add the archive character to the end of every line."""
    lines = content.splitlines()
    transformed = ""

    for line in lines:
        transformed += line + "#\n"

    return transformed


def save_file(filename: str, content: str) -> None:
    """Create or replace a file with the transformed content."""
    try:
        file: typing.IO[str] = open(filename, "w")
    except OSError as error:
        sys.stderr.write(
            f"[STDERR] Error opening file '{filename}': {error}\n"
        )
        print("Data not saved.")
        return

    try:
        file.write(content)
        print(f"Data saved in file '{filename}'.")
    except OSError as error:
        sys.stderr.write(
            f"[STDERR] Error writing file '{filename}': {error}\n"
        )
        print("Data not saved.")
    finally:
        file.close()


def get_filename() -> str:
    """Read a line from standard input without using input()."""
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    return sys.stdin.readline().rstrip("\r\n")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    content = read_file(filename)
    if content is None:
        return

    print("---")
    print()
    print(content, end="")
    print()
    print("---")

    transformed = transform_data(content)
    print("Transform data:")
    print("---")
    print()
    print(transformed, end="")
    print("---")

    new_filename = get_filename()
    if new_filename == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")
    save_file(new_filename, transformed)


if __name__ == "__main__":
    main()
