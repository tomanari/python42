from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    """Validate ingredients for dark magic."""
    allowed = dark_spell_allowed_ingredients()
    normalized_ingredients = ingredients.lower()
    is_valid = any(item in normalized_ingredients for item in allowed)
    status = "VALID" if is_valid else "INVALID"
    return f"{ingredients} - {status}"
