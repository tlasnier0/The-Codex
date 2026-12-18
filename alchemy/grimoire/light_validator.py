from . import light_spellbook


def validate_ingredients(ingredients: str) -> str:
    for ingredient in light_spellbook.light_spell_allowed_ingredients():
        if ingredient in ingredients.lower():
            return (ingredients + " - VALID")
    return (ingredients + " - INVALID")
