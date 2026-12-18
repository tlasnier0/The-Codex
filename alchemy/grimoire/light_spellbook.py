from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    return ['earth', 'air', 'fire', 'water']


def light_spell_record(spell_name: str, ingredients: str) -> str:
    status = "recorded"
    if 'INVALID' in validate_ingredients(ingredients):
        status = "rejected"
    return (f"Spell {status}: " +
            spell_name + f" ({validate_ingredients(ingredients)})")
