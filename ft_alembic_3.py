print("=== Alembic 3 ===")
print("Accessing alchemy/elements.py using 'from ... import ...' structure")
try:
    from alchemy.elements import create_air
except Exception as e:
    print(e)
print("Testing create_air: ", end="")
try:
    print(create_air(), "\n")
except Exception as e:
    print(e)
