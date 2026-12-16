def main() -> None:
    print("=== Kaboom 1 ===")
    print("Accessing dark_spellbook.py directly")
    print("The next import should fail because of a circular dependency.")
    from alchemy.grimoire.dark_spellbook import dark_spell_record

    print(dark_spell_record("Night", "Bats and frogs"))


if __name__ == "__main__":
    main()
