# Batería de ejercicios · Semana 03 · Colecciones y comprensiones

**Cómo usarla**

- Crea un archivo por ejercicio en esta carpeta, con el nombre indicado (por ejemplo `ej01_hola.py`).
- Empieza todos con la plantilla de `plantillas/ejercicio.py` (función `main()` y bloque `if __name__ == "__main__":`).
- Niveles: **Básico** (aplicar lo visto), **Medio** (combinar varias ideas), **Reto** (requiere pensar el algoritmo).
- Marca la casilla cuando funcione **y** lo hayas probado con al menos tres entradas distintas, incluida una rara (vacío, cero, negativo...).
- No hace falta hacerlos todos de golpe: son una cantera. Si quieres más, rehaz los que fallaste días después.

**Consejo de la semana:** antes de copiar una lista (`b = a`), pregúntate si quieres una copia o el mismo objeto con otro nombre. En esta semana ese error aparecerá, y comprenderlo te ahorrará horas.

## Bloque A · Listas y tuplas

- [ ] **01** · `ej01_estadisticas.py` · *Básico* · Crea una lista de 10 números y muestra suma, media, máximo, mínimo y la lista ordenada de menor a mayor y de mayor a menor.
- [ ] **02** · `ej02_sin_duplicados.py` · *Básico* · Elimina los duplicados de una lista conservando el orden original.
- [ ] **03** · `ej03_invertir.py` · *Básico* · Invierte una lista de tres formas: `reverse`, *slicing* y un bucle.
- [ ] **04** · `ej04_rotar.py` · *Medio* · Rota una lista `k` posiciones a la derecha: `[1,2,3,4,5]` con k=2 → `[4,5,1,2,3]`.
- [ ] **05** · `ej05_segundo_mayor.py` · *Medio* · Encuentra el segundo número mayor de una lista sin usar `sort` ni `sorted` (recórrela una vez).
- [ ] **06** · `ej06_mezclar_ordenadas.py` · *Medio* · Mezcla dos listas ya ordenadas en una sola ordenada sin usar `sort`.
- [ ] **07** · `ej07_aplanar.py` · *Medio* · Convierte `[[1,2],[3],[4,5,6]]` en `[1,2,3,4,5,6]`.
- [ ] **08** · `ej08_matriz.py` · *Medio* · Crea una matriz 3×3 con listas anidadas y calcula la suma de cada fila, de cada columna y de la diagonal principal.
- [ ] **09** · `ej09_transponer.py` · *Reto* · Transpón una matriz de cualquier tamaño (filas ↔ columnas).
- [ ] **10** · `ej10_notas_tuplas.py` · *Básico* · Dada una lista de tuplas `(nombre, nota)`, ordénala por nota descendente y muestra el podio con desempaquetado.

## Bloque B · Conjuntos y diccionarios

- [ ] **11** · `ej11_letras_comunes.py` · *Básico* · Pide dos palabras y muestra las letras que tienen en común, ordenadas.
- [ ] **12** · `ej12_simetrica.py` · *Básico* · Dadas dos listas, muestra los elementos que están en una sola de ellas.
- [ ] **13** · `ej13_duplicados.py` · *Medio* · Dada una lista, muestra los elementos repetidos (cada uno una sola vez).
- [ ] **14** · `ej14_frecuencia_palabras.py` · *Básico* · Cuenta cuántas veces aparece cada palabra de un texto (sin tildes ni signos) y muéstralas de mayor a menor frecuencia.
- [ ] **15** · `ej15_frecuencia_letras.py` · *Básico* · Cuenta las letras de un texto y muestra la más frecuente.
- [ ] **16** · `ej16_agenda_simple.py` · *Básico* · Crea un diccionario nombre → teléfono. Permite consultar un nombre, añadir uno y borrar otro.
- [ ] **17** · `ej17_invertir_dict.py` · *Medio* · Invierte un diccionario (clave ↔ valor). ¿Qué ocurre si hay valores repetidos? Decide cómo resolverlo.
- [ ] **18** · `ej18_agrupar_longitud.py` · *Medio* · Agrupa una lista de palabras por longitud: `{3: [...], 4: [...]}`.
- [ ] **19** · `ej19_notas_alumnos.py` · *Medio* · Con un diccionario alumno → lista de notas calcula la media de cada uno, el mejor alumno y quién suspende (media < 5).
- [ ] **20** · `ej20_anagramas.py` · *Reto* · Agrupa una lista de palabras en grupos de anagramas (pista: la clave puede ser la palabra con sus letras ordenadas).
- [ ] **21** · `ej21_sumar_dicts.py` · *Medio* · Combina dos diccionarios `{producto: unidades}` sumando las unidades de los productos repetidos.
- [ ] **22** · `ej22_inventario.py` · *Medio* · Con un diccionario de diccionarios `{producto: {"precio": ..., "stock": ...}}` calcula el valor total del inventario y los productos con poco stock.
- [ ] **23** · `ej23_counter_defaultdict.py` · *Medio* · Reescribe los ejercicios 14 y 18 usando `Counter` y `defaultdict`. Compara cuánto código ahorras.

## Bloque C · Comprensiones y retos

- [ ] **24** · `ej24_cuadrados_impares.py` · *Básico* · Crea con una comprensión la lista de cuadrados de los números impares del 1 al 20.
- [ ] **25** · `ej25_palabra_longitud.py` · *Básico* · Crea un diccionario `{palabra: longitud}` con una comprensión a partir de una lista de palabras.
- [ ] **26** · `ej26_tablero.py` · *Medio* · Genera un tablero 5×5 con comprensiones anidadas, con `0` en todas las casillas y `1` en la diagonal.
- [ ] **27** · `ej27_usuarios_email.py` · *Medio* · De una lista de correos, quédate solo con los válidos (contienen una `@` y un punto después) y devuelve la parte del usuario.
- [ ] **28** · `ej28_dos_sumas.py` · *Reto* · Dada una lista y un objetivo, devuelve los índices de dos elementos que sumen el objetivo, recorriendo la lista una sola vez (usa un diccionario).
- [ ] **29** · `ej29_comunes_en_todos.py` · *Reto* · Dados varios textos, muestra las palabras que aparecen en **todos** ellos (usa conjuntos).
- [ ] **30** · `ej30_top3.py` · *Medio* · Muestra las tres palabras más frecuentes de un texto con `Counter.most_common`.

**Total: 30 ejercicios.**
