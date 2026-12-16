import alchemy


def main() -> None:
    print("=== Alembic 1 ===")
    print("Accessing the alchemy package interface")
    print(f"Testing create_air: {alchemy.create_air()}")
    print("Now trying to access a function not exposed by the package")
    try:
        hidden_function = getattr(alchemy, "create_earth")
        print(f"Testing hidden create_earth: {hidden_function()}")
    except AttributeError as error:
        print(f"Expected error: {error}")


if __name__ == "__main__":
    main()
