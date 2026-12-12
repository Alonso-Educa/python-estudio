# Batería de ejercicios · Semana 07 · Nivel avanzado

**Cómo usarla**

- Crea un archivo por ejercicio en esta carpeta, con el nombre indicado (por ejemplo `ej01_hola.py`).
- Empieza todos con la plantilla de `plantillas/ejercicio.py` (función `main()` y bloque `if __name__ == "__main__":`).
- Niveles: **Básico** (aplicar lo visto), **Medio** (combinar varias ideas), **Reto** (requiere pensar el algoritmo).
- Marca la casilla cuando funcione **y** lo hayas probado con al menos tres entradas distintas, incluida una rara (vacío, cero, negativo...).
- No hace falta hacerlos todos de golpe: son una cantera. Si quieres más, rehaz los que fallaste días después.

**Consejo de la semana:** un generador solo se puede recorrer una vez. Si lo necesitas dos veces, o lo recreas o conviertes sus resultados en lista.

## Bloque A · Generadores e iteradores

- [ ] **01** · `ej01_cuenta_atras_gen.py` · *Básico* · Escribe un generador `cuenta_atras(n)` con `yield` y recórrelo con `for`.
- [ ] **02** · `ej02_fibonacci_gen.py` · *Medio* · Escribe un generador infinito de Fibonacci y obtén los 20 primeros con `itertools.islice`.
- [ ] **03** · `ej03_lineas_filtradas.py` · *Medio* · Escribe un generador que lea un fichero línea a línea y devuelva solo las que contengan una palabra dada.
- [ ] **04** · `ej04_suma_cuadrados.py` · *Básico* · Calcula la suma de los cuadrados de los 1 000 000 primeros números con una expresión generadora y compara la memoria con la versión de lista (`sys.getsizeof`).
- [ ] **05** · `ej05_primos_gen.py` · *Medio* · Escribe un generador infinito de números primos.
- [ ] **06** · `ej06_trozos.py` · *Medio* · Escribe `trozos(iterable, n)` que devuelva listas de `n` elementos (el último puede ser menor).
- [ ] **07** · `ej07_pipeline.py` · *Reto* · Encadena tres generadores: leer líneas → filtrar → transformar a mayúsculas. Comprueba que no se procesa nada hasta que se consume.
- [ ] **08** · `ej08_iterador_propio.py` · *Medio* · Escribe la clase `Rango(inicio, fin, paso)` con `__iter__` y `__next__`.
- [ ] **09** · `ej09_itertools_varios.py` · *Medio* · Prueba `chain`, `cycle` (con `islice`), `groupby`, `product`, `combinations` y `accumulate` en un ejemplo corto cada uno.
- [ ] **10** · `ej10_generador_agotado.py` · *Básico* · Demuestra que un generador se agota tras una pasada. Explica cómo evitarlo y cuándo conviene una lista.

## Bloque B · Decoradores y contextos

- [ ] **11** · `ej11_cronometrar.py` · *Medio* · Escribe `@cronometrar` que muestre cuánto tarda en ejecutarse una función, conservando su nombre con `functools.wraps`.
- [ ] **12** · `ej12_registrar.py` · *Medio* · Escribe `@registrar` que imprima nombre, argumentos y resultado de cada llamada.
- [ ] **13** · `ej13_repetir.py` · *Medio* · Escribe un decorador con argumento `@repetir(n)` que ejecute la función `n` veces.
- [ ] **14** · `ej14_reintentar.py` · *Reto* · Escribe `@reintentar(veces=3, esperar=0.1)` que reintente la función si lanza una excepción y relance la última si fracasa.
- [ ] **15** · `ej15_cache_propia.py` · *Medio* · Escribe `@memorizar` con un diccionario y comprueba la mejora con Fibonacci. Compárala con `functools.cache`.
- [ ] **16** · `ej16_validar_tipos.py` · *Reto* · Escribe un decorador que compruebe con `isinstance` los tipos de los argumentos según las anotaciones de la función.
- [ ] **17** · `ej17_apilar.py` · *Medio* · Apila dos decoradores sobre la misma función. Deduce el orden de ejecución y compruébalo con prints.
- [ ] **18** · `ej18_contexto_clase.py` · *Medio* · Escribe una clase con `__enter__` y `__exit__` que mida el tiempo dentro de un bloque `with`.
- [ ] **19** · `ej19_contexto_generador.py` · *Medio* · Reescribe el ejercicio anterior con `@contextmanager`.
- [ ] **20** · `ej20_directorio_temporal.py` · *Reto* · Escribe un gestor de contexto que cambie al directorio de trabajo indicado y lo restaure al salir, incluso si hay error.

## Bloque C · functools, tipado, asyncio y varios

- [ ] **21** · `ej21_partial.py` · *Básico* · Con `functools.partial` crea `cuadrado` y `cubo` a partir de `pow`.
- [ ] **22** · `ej22_reduce.py` · *Medio* · Calcula el producto de una lista y el máximo con `functools.reduce`. Comprueba que `sum` y `max` hacen lo mismo.
- [ ] **23** · `ej23_lru_cache.py` · *Medio* · Aplica `@lru_cache` a una función recursiva y consulta `cache_info()`.
- [ ] **24** · `ej24_itemgetter.py` · *Medio* · Ordena una lista de tuplas y de diccionarios con `operator.itemgetter`, y una de objetos con `attrgetter`.
- [ ] **25** · `ej25_anotaciones.py` · *Básico* · Añade anotaciones de tipo a cinco funciones tuyas de semanas anteriores. Abre el archivo en VS Code y comprueba los avisos de Pylance.
- [ ] **26** · `ej26_typed_dict.py` · *Medio* · Define un `TypedDict` o un `dataclass` para un registro de datos y úsalo como tipo de entrada de una función.
- [ ] **27** · `ej27_union_optional.py` · *Básico* · Escribe tres funciones con tipos `str | None`, `int | float` y `list[str]`, y explica en un comentario qué significa cada uno.
- [ ] **28** · `ej28_closure_contador.py` · *Medio* · Escribe `crear_contador()` que devuelva una función que incremente un contador privado usando `nonlocal`.
- [ ] **29** · `ej29_asyncio_gather.py` · *Medio* · Escribe tres corrutinas con `await asyncio.sleep(1)` y ejecútalas con `asyncio.gather`. Comprueba que tardan aproximadamente 1 s, no 3.
- [ ] **30** · `ej30_descargas_simuladas.py` · *Reto* · Simula 10 «descargas» con esperas aleatorias, primero en secuencia y luego con `asyncio.gather`, y compara tiempos.
- [ ] **31** · `ej31_walrus_match.py` · *Medio* · Usa el operador `:=` en un bucle de lectura y un `match` con patrones de lista y de diccionario para interpretar comandos.
- [ ] **32** · `ej32_desempaquetado.py` · *Básico* · Practica `*args`/`**kwargs` al llamar a funciones, `a, *resto = ...` y la unión de diccionarios con `|`.

**Total: 32 ejercicios.**
