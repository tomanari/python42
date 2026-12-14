#!/usr/bin/env python3


def secure_archive(
    filename: str,
    action: str = "read",
    content: str = ""
) -> tuple[bool, str]:
    """Safely read from or write to a file."""
    if action == "read":
        mode = "r"
    elif action == "write":
        mode = "w"
    else:
        return False, "Invalid action. Use 'read' or 'write'."

    try:
        with open(filename, mode) as file:
            if action == "read":
                file_content = file.read()
                return True, file_content

            file.write(content)
            return True, "Content successfully written to file"
    except OSError as error:
        return False, str(error)


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    result = secure_archive("/not/existing/file")
    print(result)

    print("\nUsing 'secure_archive' to read an inaccessible file:")
    result = secure_archive("/etc/master.passwd")
    print(result)

    print("\nUsing 'secure_archive' to read a regular file:")
    result = secure_archive("ancient_fragment.txt")
    print(result)

    if result[0]:
        print("\nUsing 'secure_archive' to write previous content")
        print("to a new file:")
        write_result = secure_archive(
            "new_fragment.txt",
            "write",
            result[1]
        )
        print(write_result)


if __name__ == "__main__":
    main()
