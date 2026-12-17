print("=== Alembic 0 ===")
print("Using: 'import ...' structure to access elements.py")
try:
    import elements
except Exception as e:
    print(e)
print("Testing create_fire: ", end="")
try:
    print(elements.create_fire(), "\n")
except Exception as e:
    print(e)
