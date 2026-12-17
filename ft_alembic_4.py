print("=== Alembic 4 ===")
print("Accessing the alchemy module using 'import alchemy'")
try:
    import alchemy
except Exception as e:
    print(e)

print("Testing create_air: ", end="")
try:
    print(alchemy.create_air(), "\n")
except Exception as e:
    print(e)

print("Now show that not all functions can be reached"
      "\nThis will raise an exception!")
print("Testing the hidden create_earth: ", end="")
print(alchemy.create_earth(), "\n")
