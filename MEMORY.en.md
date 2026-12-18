# Memory, garbage collection, and cleanup

[Español](MEMORIA.md) · [English](MEMORY.en.md)

## What we want to teach

Distinguish three things: stopping use of a value, reclaiming its memory, and closing external resources. Collecting an object does not necessarily resolve an open file, connection, or subscription it represents.

## Who manages memory

In CPython, reference counting is complemented by a cycle collector. Other implementations may manage memory differently. An object becomes unavailable to your code when no useful references remain, but there is no universal destruction timing to rely on.

## How to clean up correctly

Use with for files and other context managers. Close connections according to their API. del name removes a binding rather than acting as free(object), and does not portably close resources.

```python
items = [1, 2, 3]
alias = items
del items
# alias mantiene viva la lista / alias keeps the list alive.
assert alias == [1, 2, 3]
# Para un archivo real / For a real file:
# with open("notes.txt", encoding="utf-8") as handle:
#     text = handle.read()
```

This fragment illustrates the idea; a function or method needs its language context and imports. See the resource lessons for complete examples.

## What can go wrong

Global lists, unbounded caches, and closures can retain objects. Do not call gc.collect on every operation: investigate with tracemalloc and measurements first. Memory reserved by the interpreter does not always immediately decrease in the system monitor.

## Teaching exercise

Draw who retains each reference and who owns each resource. Add an alias, early return, or exception and explain what is released, when, and what may remain alive. Distinguish logical bytes, reserved capacity, and OS-reported memory: they do not always decrease together. Do not use sleeps or forced GC to demonstrate a nonexistent guarantee.

## References

[GC de Python](https://docs.python.org/3/library/gc.html) · [with](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement)

[README](README.en.md)
