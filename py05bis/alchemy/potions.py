from elements import create_fire, create_water

from .elements import create_air, create_earth


def healing_potion() -> str:
    """Brew a healing potion using earth and air."""
    earth = create_earth()
    air = create_air()
    return f"Healing potion brewed with '{earth}' and '{air}'"


def strength_potion() -> str:
    """Brew a strength potion using fire and water."""
    fire = create_fire()
    water = create_water()
    return f"Strength potion brewed with '{fire}' and '{water}'"
