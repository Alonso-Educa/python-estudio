"""Semana 7 · Apuntes 3: tipado, functools, operator, match y asyncio."""
import asyncio
import time
from dataclasses import dataclass
from functools import lru_cache, partial, reduce
from operator import attrgetter, itemgetter
from typing import TypedDict


# ------------------------------------------------------------- anotaciones de tipo
def media(notas: list[float]) -> float | None:
    """Devuelve la media o None si no hay notas."""
    return sum(notas) / len(notas) if notas else None


def contar(palabras: list[str]) -> dict[str, int]:
    resultado: dict[str, int] = {}
    for p in palabras:
        resultado[p] = resultado.get(p, 0) + 1
    return resultado


class Registro(TypedDict):
    nombre: str
    edad: int


def saludo(r: Registro) -> str:
    return f"{r['nombre']} tiene {r['edad']} años"


print(media([7, 9]), media([]), contar(["a", "b", "a"]))
print(saludo({"nombre": "Ana", "edad": 30}))
# Python NO comprueba los tipos al ejecutar: media("hola") fallaría por otra causa.
# El editor (Pylance) y herramientas como mypy sí te avisan antes de ejecutar.


# ------------------------------------------------------------- functools
cuadrado = partial(pow, exp=2)           # fija un argumento
print(cuadrado(7), partial(int, base=2)("1010"))

print(reduce(lambda acumulado, x: acumulado * x, [1, 2, 3, 4], 1))


@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(80), fib.cache_info())


# ------------------------------------------------------------- operator
alumnos = [("Ana", 7), ("Luis", 9), ("Eva", 5)]
print(sorted(alumnos, key=itemgetter(1), reverse=True))


@dataclass
class Libro:
    titulo: str
    paginas: int


libros = [Libro("B", 300), Libro("A", 120)]
print(sorted(libros, key=attrgetter("paginas")))


# ------------------------------------------------------------- walrus y match
datos = iter(["uno", "dos", "", "tres"])
while (linea := next(datos)) != "":        # asigna y compara a la vez
    print("leído:", linea)


def interpretar(evento):
    match evento:
        case {"tipo": "click", "x": x, "y": y}:
            return f"click en ({x}, {y})"
        case {"tipo": "tecla", "valor": str(v)} if len(v) == 1:
            return f"tecla {v}"
        case [primero, *_]:
            return f"lista que empieza por {primero}"
        case _:
            return "desconocido"


print(interpretar({"tipo": "click", "x": 3, "y": 4}))
print(interpretar({"tipo": "tecla", "valor": "q"}))
print(interpretar([9, 8, 7]))
print(interpretar(42))


# ------------------------------------------------------------- asyncio
async def tarea(nombre, segundos):
    await asyncio.sleep(segundos)           # cede el control mientras espera
    return f"{nombre} terminó"


async def principal():
    inicio = time.perf_counter()
    resultados = await asyncio.gather(
        tarea("A", 0.3), tarea("B", 0.3), tarea("C", 0.3)
    )
    print(resultados, f"en {time.perf_counter() - inicio:.2f} s (no 0.9)")

    inicio = time.perf_counter()
    for nombre in "ABC":                    # en secuencia: se suman las esperas
        await tarea(nombre, 0.3)
    print(f"en secuencia: {time.perf_counter() - inicio:.2f} s")


asyncio.run(principal())
