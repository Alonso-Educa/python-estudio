# Errores típicos y trucos · Semana 7

## Errores que vas a ver

| Problema | Causa | Arreglo |
| --- | --- | --- |
| El generador devuelve vacío la segunda vez | Está agotado | Vuelve a crearlo o guarda `list(gen)` |
| `TypeError: 'generator' object is not subscriptable` | Los generadores no admiten `[]` | Convierte a lista o usa `itertools.islice` |
| El decorador hace que `func.__name__` sea `envoltura` | Falta `@functools.wraps(func)` | Añádelo en la función interna |
| Decorador con argumentos no funciona | Faltan tres niveles (fábrica → decorador → envoltura) | Revisa que devuelves cada nivel |
| Decoradores apilados dan resultados confusos | Se aplican de abajo arriba | `@a` sobre `@b` equivale a `a(b(f))` |
| `RuntimeWarning: coroutine ... was never awaited` | Llamaste a una corrutina sin `await` | `await corrutina()` o `asyncio.run(...)` |
| `asyncio.run()` dentro de un cuaderno o bucle ya activo | Ya hay un bucle en marcha | En scripts normales está bien; en cuadernos usa `await` directamente |
| `time.sleep` dentro de una corrutina bloquea todo | Bloquea el bucle de eventos | Usa `await asyncio.sleep` |
| `async` no acelera un cálculo pesado | Solo ayuda cuando se espera (red, disco) | Para cálculo usa `multiprocessing` |
| Las anotaciones no impiden errores al ejecutar | Son informativas | Revisa con Pylance o `mypy` |

## Trucos

- Una **expresión generadora** (`(x for x in ...)`) es una lista perezosa: perfecta dentro de `sum`, `any`, `all`, `max`.
- `any(...)` y `all(...)` cortan en cuanto saben el resultado; eso es más eficiente que construir una lista.
- Un decorador se entiende mejor si primero lo escribes **sin** la sintaxis `@`: `f = cronometrar(f)`.
- `functools.cache` es el decorador más rentable: una línea que convierte una recursión exponencial en lineal.
- `contextlib.suppress(FileNotFoundError)` evita un `try/except` cuando el error no importa.
- Usa `from __future__ import annotations` si quieres anotaciones como texto y evitar problemas de orden de definición.
- `asyncio.gather(*tareas)` espera a todas y devuelve los resultados en orden.
- Antes de optimizar, **mide** (`time.perf_counter`, `timeit`). Lo que crees lento casi nunca lo es.

## Autotest

1. ¿Qué diferencia hay entre `return` y `yield`?
2. ¿Qué imprime `def g(): yield 1; yield 2` y `it = g(); next(it); next(it); next(it)`?
3. ¿Cuántas funciones anidadas necesita un decorador con argumentos?
4. ¿Qué dos métodos define un gestor de contexto?
5. ¿Qué diferencia hay entre `await` y `asyncio.gather`?

Respuestas: 1) `return` termina la función; `yield` la pausa y la reanuda en la siguiente petición; 2) la tercera llamada lanza `StopIteration`; 3) tres; 4) `__enter__` y `__exit__`; 5) `await` espera una corrutina; `gather` lanza varias a la vez y espera a todas.
