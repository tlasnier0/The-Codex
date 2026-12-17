print("=== Alembic 1 ===")
print("Using: 'from ... import ...' structure to access elements.py")
try:
    from elements import create_water
except Exception as e:
    print(e)
print("Testing create_water: ", end="")
try:
    print(create_water(), "\n")
except Exception as e:
    print(e)
