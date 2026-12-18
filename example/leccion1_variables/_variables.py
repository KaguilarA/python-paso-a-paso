# ES: Variables y asignación — _variables.md
# EN: Variables and assignment — _variables.en.md

# ES: let no existe en Python: = enlaza un nombre con un objeto.
# EN: Python has no let: = binds a name to an object.
count = 1
# ES: += calcula otro entero y vuelve a enlazar el nombre; los enteros son inmutables.
# EN: += computes another integer and rebinds the name; integers are immutable.
count += 1
# ES: f antes del texto permite insertar expresiones entre llaves.
# EN: f before the string inserts expressions inside braces.
print(f"count={count}")
assert count == 2
