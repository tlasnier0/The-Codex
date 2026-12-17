print("=== Alembic 5 ===")
print("Accessing the alchemy module using 'from alchemy import ...'")
try:
    from alchemy import create_air
except Exception as e:
    print(e)

print("Testing create_air: ", end="")
try:
    print(create_air(), "\n")
except Exception as e:
    print(e)
