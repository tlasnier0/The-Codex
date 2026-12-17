print("=== Alembic 2 ===")
print("Accessing alchemy/elements.py using 'import ...' structure")
try:
    import alchemy.elements
except Exception as e:
    print(e)
print("Testing create_earth: ", end="")
try:
    print(alchemy.elements.create_earth(), "\n")
except Exception as e:
    print(e)
