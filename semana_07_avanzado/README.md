# Semana 07 · Nivel avanzado: generadores, decoradores, tipado y asincronía

**Objetivo:** dominar las herramientas que separan al programador que «sabe Python» del que lo usa con fluidez: iteración perezosa, decoradores, gestores de contexto, anotaciones de tipo y asincronía.

**Teoría de referencia:** sección 12 (Nivel avanzado).

## Qué debes dominar al terminar

- [ ] Escribir generadores con `yield` y expresiones generadoras, y explicar por qué ahorran memoria.
- [ ] Crear iteradores con `__iter__` y `__next__`, y usar `itertools`.
- [ ] Escribir decoradores con y sin argumentos usando `functools.wraps`.
- [ ] Escribir gestores de contexto con clase y con `@contextmanager`.
- [ ] Usar `functools` (`partial`, `reduce`, `lru_cache`) y `operator` (`itemgetter`, `attrgetter`).
- [ ] Entender los cierres (*closures*) y `nonlocal`.
- [ ] Anotar funciones con tipos (`list[int]`, `str | None`, `dict[str, float]`) y leer los avisos del editor.
- [ ] Usar `async`/`await` con `asyncio.gather` y explicar cuándo ayuda y cuándo no.

## Plan de la semana (aprox. 1 hora por sesión, 5 sesiones)

| Sesión | Qué hacer |
| --- | --- |
| 1 | Lee la sección 12 de la chuleta. Ejecuta `apuntes/01_generadores_e_iteradores.py`. |
| 2 | Ejecuta `apuntes/02_decoradores_y_contextos.py`. Haz los ejercicios 1 a 10 (generadores e iteradores). |
| 3 | Ejercicios 11 a 20 (decoradores y gestores de contexto). |
| 4 | Ejecuta `apuntes/03_tipado_functools_asyncio.py`. Ejercicios 21 a 32. Lee `apuntes/errores_y_trucos.md`. |
| 5 | Proyecto: `proyecto/ENUNCIADO.md`. Hazlo por fases y sube el resultado a GitHub. |

Si un día te sobra tiempo, haz ejercicios extra de `ejercicios/ejercicios.md` o un reto de `../repaso_continuo/retos_mixtos.md`.

## Repaso espaciado (10 min al empezar cada sesión)

Antes de empezar, rehaz **sin mirar la chuleta** dos ejercicios de la semana 06 (elige uno que te costara y otro al azar). Si lo haces sin fallar, pasa al contenido nuevo; si fallas, apunta el motivo en `docs/registro_de_progreso.md`.

## Archivos de esta carpeta

- `apuntes/`: material para leer y ejecutar.
  - `01_generadores_e_iteradores.py`: `yield`, expresiones generadoras, iteradores propios e `itertools`.
  - `02_decoradores_y_contextos.py`: closures, decoradores (con y sin argumentos), `with` propio y `contextmanager`.
  - `03_tipado_functools_asyncio.py`: anotaciones de tipo, `functools`, `operator`, `match` avanzado y `asyncio`.
  - `errores_y_trucos.md`: generadores agotados, orden de decoradores y errores típicos con `async`.
- `ejercicios/ejercicios.md`: batería de ejercicios. Crea cada solución en `ejercicios/` con el nombre indicado.
- `proyecto/ENUNCIADO.md`: proyecto de cierre: **Analizador de registros (logs)**.

## Criterio de superación

Pasas a la semana siguiente cuando:

1. Has marcado todos los puntos de «Qué debes dominar».
2. Has hecho al menos **todos los ejercicios Básicos y la mitad de los Medios**.
3. El proyecto cumple los requisitos mínimos de su enunciado y está subido a GitHub.
4. Puedes rehacer, sin ayuda, tres ejercicios elegidos al azar.
