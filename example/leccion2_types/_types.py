# ES: Tipos y conversiones — _types.md
# EN: Types and conversions — _types.en.md

# ES: Los objetos tienen tipo; las anotaciones no son necesarias para crearlos.
# EN: Objects have types; annotations are unnecessary for creating them.
age = 30
price = 9.5
active = True
missing = None
# ES: int convierte texto numérico a entero; type permite inspeccionar el tipo.
# EN: int converts numeric text to an integer; type inspects the type.
parsed = int("42")
print(type(age).__name__, type(price).__name__, active, missing, parsed)
assert parsed == 42
