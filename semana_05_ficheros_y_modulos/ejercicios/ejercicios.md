# Batería de ejercicios · Semana 05 · Ficheros, módulos y librería estándar

**Cómo usarla**

- Crea un archivo por ejercicio en esta carpeta, con el nombre indicado (por ejemplo `ej01_hola.py`).
- Empieza todos con la plantilla de `plantillas/ejercicio.py` (función `main()` y bloque `if __name__ == "__main__":`).
- Niveles: **Básico** (aplicar lo visto), **Medio** (combinar varias ideas), **Reto** (requiere pensar el algoritmo).
- Marca la casilla cuando funcione **y** lo hayas probado con al menos tres entradas distintas, incluida una rara (vacío, cero, negativo...).
- No hace falta hacerlos todos de golpe: son una cantera. Si quieres más, rehaz los que fallaste días después.

**Consejo de la semana:** usa siempre `with open(...)` y `encoding="utf-8"`. Y ojo con el modo `w`: borra el fichero en cuanto lo abres.

## Bloque A · Ficheros de texto

- [ ] **01** · `ej01_escribir.py` · *Básico* · Escribe 10 líneas numeradas en `datos.txt` con modo `w`. Después ábrelo y comprueba el contenido.
- [ ] **02** · `ej02_contar.py` · *Básico* · Lee un fichero y muestra cuántas líneas, palabras y caracteres tiene.
- [ ] **03** · `ej03_anexar.py` · *Básico* · Añade con modo `a` una línea con la fecha y hora actual a `registro.txt` cada vez que se ejecute el programa.
- [ ] **04** · `ej04_numerar.py` · *Básico* · Muestra el contenido de un fichero con los números de línea delante.
- [ ] **05** · `ej05_buscar.py` · *Medio* · Pide una palabra y muestra las líneas de un fichero que la contienen, con su número de línea.
- [ ] **06** · `ej06_reemplazar.py` · *Medio* · Copia un fichero a otro sustituyendo una palabra por otra.
- [ ] **07** · `ej07_frecuencias.py` · *Medio* · Cuenta las palabras de un texto largo y guarda en otro fichero las 20 más frecuentes ordenadas.
- [ ] **08** · `ej08_tildes.py` · *Básico* · Escribe y lee un fichero con tildes y eñes usando `encoding="utf-8"`. Prueba qué pasa si omites el parámetro.
- [ ] **09** · `ej09_invertir_lineas.py` · *Medio* · Escribe en un fichero nuevo las líneas de otro en orden inverso.
- [ ] **10** · `ej10_ultimas.py` · *Reto* · Muestra las últimas 5 líneas de un fichero grande sin cargarlo entero en memoria (pista: `collections.deque` con `maxlen`).

## Bloque B · CSV, JSON y rutas

- [ ] **11** · `ej11_escribir_csv.py` · *Básico* · Crea `alumnos.csv` con columnas nombre, curso y nota usando `csv.writer`.
- [ ] **12** · `ej12_leer_csv.py` · *Básico* · Lee `alumnos.csv` con `DictReader` y calcula la nota media y el mejor alumno.
- [ ] **13** · `ej13_filtrar_csv.py` · *Medio* · Guarda en `aprobados.csv` solo las filas con nota mayor o igual que 5.
- [ ] **14** · `ej14_csv_a_json.py` · *Medio* · Convierte `alumnos.csv` a `alumnos.json` (lista de diccionarios) y comprueba que las notas sean números.
- [ ] **15** · `ej15_json_guardar.py` · *Básico* · Guarda un diccionario con listas y diccionarios anidados en JSON con `indent=2` y `ensure_ascii=False`, y léelo de nuevo.
- [ ] **16** · `ej16_json_tareas.py` · *Medio* · Gestiona una lista de tareas en `tareas.json`: añadir, listar y borrar. Debe conservar los datos entre ejecuciones.
- [ ] **17** · `ej17_json_navegar.py` · *Medio* · Dado un JSON anidado (créalo tú, p. ej. un pedido con líneas), extrae el total y la lista de productos.
- [ ] **18** · `ej18_fechas_json.py` · *Medio* · Guarda un diccionario con una fecha en JSON (convierte con `isoformat`) y recupérala como `datetime`.
- [ ] **19** · `ej19_listar_py.py` · *Básico* · Con `pathlib`, lista todos los archivos `.py` de una carpeta y su tamaño en bytes.
- [ ] **20** · `ej20_estructura.py` · *Básico* · Crea con `pathlib` la estructura `proyecto/{datos,informes,copias}` y comprueba que existe.
- [ ] **21** · `ej21_organizar.py` · *Reto* · En una carpeta de pruebas con archivos de varias extensiones, mueve cada archivo a una subcarpeta con el nombre de su extensión.
- [ ] **22** · `ej22_lineas_codigo.py` · *Medio* · Recorre todo este repositorio con `Path.rglob("*.py")` y cuenta cuántas líneas de código has escrito.

## Bloque C · Módulos y librería estándar

- [ ] **23** · `ej23_modulo_propio.py` · *Básico* · Crea `utilidades.py` con tres funciones y úsalas desde otro archivo con `import` y con `from ... import`.
- [ ] **24** · `ej24_main_guard.py` · *Básico* · Añade a `utilidades.py` un bloque `if __name__ == "__main__":` con pruebas. Comprueba que no se ejecuta al importarlo.
- [ ] **25** · `ej25_fechas.py` · *Medio* · Con `datetime`: días que faltan para tu próximo cumpleaños, edad exacta en años, y fecha en formato `dd/mm/aaaa`.
- [ ] **26** · `ej26_dados.py` · *Medio* · Simula 10 000 tiradas de dos dados con `random` y muestra la frecuencia de cada suma con barras de `#`.
- [ ] **27** · `ej27_collections.py` · *Medio* · Usa `Counter`, `deque` y `namedtuple` en un ejemplo corto cada uno.
- [ ] **28** · `ej28_regex.py` · *Reto* · Con `re`, extrae de un texto todas las direcciones de correo y todos los teléfonos de 9 dígitos.
- [ ] **29** · `ej29_itertools.py` · *Medio* · Con `itertools` genera todas las combinaciones de 2 elementos de una lista y todas las permutaciones de 3 letras.
- [ ] **30** · `ej30_statistics.py` · *Básico* · Calcula media, mediana, moda y desviación típica de una lista con el módulo `statistics`.
- [ ] **31** · `ej31_logging.py` · *Medio* · Sustituye los `print` de un programa tuyo por `logging` (nivel INFO en pantalla y DEBUG en fichero).
- [ ] **32** · `ej32_paquete.py` · *Reto* · Crea un paquete `mi_paquete/` con `__init__.py` y dos módulos. Impórtalo desde un archivo fuera del paquete.

**Total: 32 ejercicios.**
