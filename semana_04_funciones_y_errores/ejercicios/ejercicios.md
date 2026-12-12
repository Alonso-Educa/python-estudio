# Batería de ejercicios · Semana 04 · Funciones y excepciones

**Cómo usarla**

- Crea un archivo por ejercicio en esta carpeta, con el nombre indicado (por ejemplo `ej01_hola.py`).
- Empieza todos con la plantilla de `plantillas/ejercicio.py` (función `main()` y bloque `if __name__ == "__main__":`).
- Niveles: **Básico** (aplicar lo visto), **Medio** (combinar varias ideas), **Reto** (requiere pensar el algoritmo).
- Marca la casilla cuando funcione **y** lo hayas probado con al menos tres entradas distintas, incluida una rara (vacío, cero, negativo...).
- No hace falta hacerlos todos de golpe: son una cantera. Si quieres más, rehaz los que fallaste días después.

**Consejo de la semana:** una función debe hacer una cosa y devolver su resultado, no imprimirlo. Imprime solo en las funciones cuyo único trabajo es comunicar con el usuario.

## Bloque A · Funciones básicas

- [ ] **01** · `ej01_es_par.py` · *Básico* · Escribe `es_par(n)` que devuelva `True` o `False`. Úsala para filtrar una lista.
- [ ] **02** · `ej02_maximo.py` · *Básico* · Escribe `maximo(*numeros)` que devuelva el mayor de los argumentos sin usar `max`.
- [ ] **03** · `ej03_media.py` · *Básico* · Escribe `media(lista)` que devuelva la media, o `None` si la lista está vacía.
- [ ] **04** · `ej04_factorial.py` · *Básico* · Escribe `factorial(n)` de forma iterativa y de forma recursiva. Comprueba que dan el mismo resultado.
- [ ] **05** · `ej05_fibonacci.py` · *Medio* · Escribe `fibonacci(n)` recursivo y una versión con memoización usando un diccionario. Mide la diferencia con `n = 35`.
- [ ] **06** · `ej06_primos.py` · *Medio* · Escribe `es_primo(n)` y `primos_hasta(n)`; la segunda debe usar la primera.
- [ ] **07** · `ej07_contar_vocales.py` · *Básico* · Escribe `contar_vocales(texto, con_tildes=False)` con parámetro opcional.
- [ ] **08** · `ej08_saludar.py` · *Básico* · Escribe `saludar(nombre, saludo="Hola", exclamacion=True)` y llámala con argumentos posicionales y con nombre.
- [ ] **09** · `ej09_ficha.py` · *Medio* · Escribe `crear_ficha(**datos)` que devuelva un texto con una línea por cada dato recibido.
- [ ] **10** · `ej10_estadisticas.py` · *Básico* · Escribe `estadisticas(lista)` que devuelva una tupla `(minimo, maximo, media)` y desempaquétala al llamarla.

## Bloque B · Funciones de orden superior y recursividad

- [ ] **11** · `ej11_aplicar.py` · *Medio* · Escribe `aplicar(lista, funcion)` que devuelva una lista con el resultado de aplicar la función a cada elemento. Pruébala con `lambda`.
- [ ] **12** · `ej12_ordenar_dicts.py` · *Medio* · Ordena una lista de diccionarios `{nombre, edad, nota}` primero por nota descendente y, en caso de empate, por nombre.
- [ ] **13** · `ej13_map_filter.py` · *Medio* · Reescribe con comprensiones tres ejemplos que uses con `map` y `filter` y compara cuál lees mejor.
- [ ] **14** · `ej14_palindromo_anagrama.py` · *Medio* · Escribe `es_palindromo(texto)` y `son_anagramas(a, b)` ignorando mayúsculas y espacios.
- [ ] **15** · `ej15_validar_dni.py` · *Medio* · Escribe `letra_dni(numero)` (resto de dividir entre 23 y tabla de letras `TRWAGMYFPDXBNJZSQVHLCKE`) y `validar_dni(texto)`.
- [ ] **16** · `ej16_recursivas.py` · *Medio* · Escribe, de forma recursiva, `suma_digitos(n)`, `potencia(base, exp)` e `invertir(texto)`.
- [ ] **17** · `ej17_hanoi.py` · *Reto* · Resuelve las Torres de Hanói recursivamente para `n` discos y muestra cada movimiento.
- [ ] **18** · `ej18_ambito.py` · *Básico* · Escribe un programa con una variable global y otra local con el mismo nombre. Explica en comentarios qué valor ve cada función y qué hace `global`.
- [ ] **19** · `ej19_docstrings.py` · *Básico* · Añade docstrings con descripción, parámetros y retorno a cinco funciones que ya hayas escrito. Comprueba el resultado con `help(funcion)`.
- [ ] **20** · `ej20_composicion.py` · *Medio* · Escribe `componer(f, g)` que devuelva una función `h(x) = f(g(x))`. Pruébala con dos `lambda`.

## Bloque C · Excepciones

- [ ] **21** · `ej21_pedir_entero.py` · *Medio* · Escribe `pedir_entero(mensaje, minimo, maximo)` que repita la pregunta hasta que el usuario dé un entero válido en el rango.
- [ ] **22** · `ej22_division_segura.py` · *Básico* · Escribe `dividir(a, b)` que devuelva `None` si `b` es cero y muestre un aviso en lugar de romper el programa.
- [ ] **23** · `ej23_fichero_inexistente.py` · *Básico* · Intenta abrir un fichero que no existe y captura `FileNotFoundError` con un mensaje amigable.
- [ ] **24** · `ej24_saldo_insuficiente.py` · *Medio* · Crea la excepción `SaldoInsuficiente` y una función `retirar(saldo, cantidad)` que la lance si no hay fondos.
- [ ] **25** · `ej25_nota_valida.py` · *Básico* · Escribe `validar_nota(valor)` que lance `ValueError` con un mensaje claro si no es un número entre 0 y 10.
- [ ] **26** · `ej26_finally.py` · *Medio* · Simula abrir y cerrar un recurso con prints. Demuestra que `finally` se ejecuta tanto si hay error como si no.
- [ ] **27** · `ej27_convertir_lista.py` · *Medio* · Convierte una lista de cadenas a enteros ignorando las que no se puedan convertir y cuenta cuántos errores hubo.
- [ ] **28** · `ej28_reintentos.py` · *Reto* · Escribe una función que intente una operación que falle al azar (`random`) hasta 3 veces y muestre cuántos intentos necesitó.
- [ ] **29** · `ej29_provocar_errores.py` · *Básico* · Provoca a propósito `NameError`, `TypeError`, `IndexError`, `KeyError`, `ValueError` y `ZeroDivisionError`. Para cada uno copia el mensaje y explica la causa.
- [ ] **30** · `ej30_asserts.py` · *Medio* · Escribe cinco `assert` para comprobar tus funciones del bloque A, y uno que falle a propósito para ver el mensaje.

**Total: 30 ejercicios.**
