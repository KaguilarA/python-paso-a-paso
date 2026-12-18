# ES: Texto y Unicode — _strings.md
# EN: Text and Unicode — _strings.en.md

# ES: str es texto Unicode inmutable; bytes almacena los bytes codificados.
# EN: str is immutable Unicode text; bytes holds encoded bytes.
text = "café"
encoded = text.encode("utf-8")
# ES: El límite final de un slice se excluye; no modifica el texto original.
# EN: A slice excludes its endpoint; it does not change the original text.
print(text[:3], len(text), len(encoded))
assert len(text) == 4 and len(encoded) == 5
