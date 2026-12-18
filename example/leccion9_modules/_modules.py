# ES: Módulos e importaciones — _modules.md
# EN: Modules and imports — _modules.en.md

# ES: import carga un módulo; from importa un nombre concreto de él.
# EN: import loads a module; from imports a specific name from it.
import math
from pathlib import PurePath

def describe() -> str:
    # ES: PurePath manipula rutas sin crear archivos en el disco.
    # EN: PurePath manipulates paths without creating files on disk.
    return f"{PurePath('lessons') / 'python.py'}; sqrt(16)={math.sqrt(16)}"

# ES: Importar este archivo permite usar describe sin imprimir nada.
# EN: Importing this file lets callers use describe without printing anything.
if __name__ == "__main__":
    print(describe())
