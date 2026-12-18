# ES: Colecciones — _collections.md
# EN: Collections — _collections.en.md

# ES: Una lista mantiene orden y permite modificaciones.
# EN: A list keeps order and allows changes.
topics = ["variables", "functions"]
topics.append("collections")
# ES: Tupla: secuencia inmutable; set: elementos únicos; dict: claves y valores.
# EN: Tuple: immutable sequence; set: unique elements; dict: keys and values.
point = (2, 3)
unique = {"Rust", "Go", "Rust"}
counts = {"Python": 1}
# ES: get ofrece un valor por defecto si la clave falta.
# EN: get provides a default value when a key is missing.
print(topics, point, sorted(unique), counts.get("SQL", 0))
assert len(unique) == 2
