# ES: Condiciones y bucles — _control_flow.md
# EN: Conditions and loops — _control_flow.en.md

# ES: range excluye el extremo final; range(1, 6) produce 1 a 5.
# EN: range excludes its endpoint; range(1, 6) produces 1 through 5.
total = 0
for number in range(1, 6):
    total += number
# ES: La condición decide cuál de los bloques indentados se ejecuta.
# EN: The condition decides which indented block runs.
if total > 10:
    print("large / grande", total)
else:
    print("small / pequeño", total)
# ES: El contador cambia para que while termine.
# EN: The counter changes so while terminates.
remaining = 2
while remaining > 0:
    remaining -= 1
assert total == 15 and remaining == 0
