# ES: Referencias y mutabilidad — _references.md
# EN: References and mutability — _references.en.md

# ES: La asignación no clona una lista: ambos nombres apuntan al mismo objeto.
# EN: Assignment does not clone a list: both names reference the same object.
original = [1, 2]
alias = original
alias.append(3)
# ES: copy crea otra lista, pero no copia profundamente sus elementos.
# EN: copy creates a different list, but does not deeply copy its elements.
copied = original.copy()
copied.append(4)
print(original, copied)
# ES: is compara identidad, == compara igualdad de valores.
# EN: is compares identity, == compares value equality.
assert alias is original and copied is not original
assert original == [1, 2, 3]
