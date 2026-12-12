# Retos mixtos de repaso

Ejercicios que combinan varias semanas. Úsalos cuando termines una semana, cuando tengas un rato libre o para el repaso espaciado de 10 minutos. Cada reto indica entre paréntesis las semanas que necesita.

**Cómo usarlos:** crea cada solución en `repaso_continuo/` como `reto01_nombre.py`. Marca la casilla cuando funcione y lo hayas probado con entradas raras. Vuelve a hacer un par de ellos cada dos semanas **sin mirar la solución anterior**.

## Nivel 1 · Tras la semana 3

- [ ] **01** · `reto01_contar_palabras.py` · (1-3) Pide un texto y muestra cuántas palabras tiene, las 3 más frecuentes y la palabra más larga.
- [ ] **02** · `reto02_votaciones.py` · (2-3) Lee votos hasta escribir «fin» y muestra el recuento por candidato y el ganador (con empate).
- [ ] **03** · `reto03_matriz_espiral.py` · (2-3) Dada una matriz, muestra sus elementos recorriéndola en espiral.
- [ ] **04** · `reto04_agenda_cumples.py` · (3) Guarda cumpleaños en un diccionario `{nombre: (dia, mes)}` y muestra los de un mes.
- [ ] **05** · `reto05_ahorcado.py` · (1-3) El juego del ahorcado con una lista de palabras, letras acertadas en un conjunto y 6 fallos máximos.
- [ ] **06** · `reto06_conversor_romanos.py` · (2-3) Convierte de entero a número romano y al revés.
- [ ] **07** · `reto07_tres_en_raya.py` · (2-3) Tablero de tres en raya para dos jugadores, con detección de ganador y de empate.
- [ ] **08** · `reto08_caja_registradora.py` · (1-3) Dado un importe en céntimos y los billetes disponibles, calcula el cambio con el menor número de piezas.
- [ ] **09** · `reto09_sopa_letras.py` · (2-3) Busca una palabra en una cuadrícula de letras (horizontal, vertical y diagonal).
- [ ] **10** · `reto10_rpg_dados.py` · (2-3) Simula combates entre dos personajes con dados y puntos de vida hasta que uno gane.

## Nivel 2 · Tras la semana 5

- [ ] **11** · `reto11_validar_dni_nie.py` · (4) Valida DNI y NIE (letra de control) con funciones y excepciones propias.
- [ ] **12** · `reto12_estadisticas_csv.py` · (3-5) Lee un CSV de ventas y muestra totales por producto y por mes, y el mejor día.
- [ ] **13** · `reto13_diario.py` · (4-5) Un diario personal: cada entrada se guarda en un fichero con la fecha; permite buscar por palabra y por fecha.
- [ ] **14** · `reto14_gastos.py` · (3-5) Control de gastos con categorías y presupuestos mensuales, guardado en JSON, con aviso al pasarte.
- [ ] **15** · `reto15_renombrar_masivo.py` · (5) Renombra los archivos de una carpeta de pruebas con un patrón (`foto_001.jpg`...) sin sobrescribir ninguno.
- [ ] **16** · `reto16_calculadora_expresiones.py` · (2-4) Evalúa expresiones como `3 + 4 * 2` respetando la precedencia, sin usar `eval`.
- [ ] **17** · `reto17_quiz.py` · (3-5) Un cuestionario leído desde un JSON de preguntas, con puntuación y ranking guardado en un fichero.
- [ ] **18** · `reto18_duplicados.py` · (5) Busca archivos duplicados en una carpeta comparando tamaño y contenido (hash con `hashlib`).
- [ ] **19** · `reto19_limpiar_datos.py` · (3-5) Limpia un CSV desordenado: espacios, mayúsculas, fechas en formatos distintos y filas repetidas.
- [ ] **20** · `reto20_planificador.py` · (3-5) Reparte tareas de duración variable en días de 8 horas y muestra el calendario resultante.

## Nivel 3 · Tras la semana 7

- [ ] **21** · `reto21_cola_prioridad.py` · (6) Implementa una cola de prioridad con clases y compara con `heapq`.
- [ ] **22** · `reto22_juego_vida.py` · (3-6) El juego de la vida de Conway en una cuadrícula de consola con generaciones.
- [ ] **23** · `reto23_cache_con_expiracion.py` · (7) Un decorador de caché cuyos valores caducan a los N segundos.
- [ ] **24** · `reto24_mini_pandas.py` · (6-7) Una clase `Tabla` que cargue un CSV y permita filtrar, ordenar y agrupar con métodos encadenados.
- [ ] **25** · `reto25_tokenizador.py` · (3-7) Divide un texto en palabras, números y signos con `re` y un generador.
- [ ] **26** · `reto26_biblioteca_plugins.py` · (6-7) Un sistema de «plugins»: clases que se registran con un decorador y se ejecutan en orden.
- [ ] **27** · `reto27_cronometro_contexto.py` · (7) Un gestor de contexto que acumule tiempos por etiqueta y muestre un resumen al final.
- [ ] **28** · `reto28_descargas_async.py` · (7) Simula 20 descargas con esperas aleatorias, limitadas a 5 a la vez con `asyncio.Semaphore`.

## Nivel 4 · Tras la semana 8

- [ ] **29** · `reto29_tienda_sqlite.py` · (4-8) Una tienda con productos, clientes y pedidos en SQLite, y un informe de ventas por mes.
- [ ] **30** · `reto30_tests_para_todo.py` · (8) Escribe pruebas para un proyecto de una semana anterior hasta superar el 80 % de cobertura.
- [ ] **31** · `reto31_clon_todo_cli.py` · (5-8) Un gestor de tareas con SQLite y subcomandos (`anadir`, `listar`, `completar`) usando `argparse`.
- [ ] **32** · `reto32_proyecto_libre.py` · (todas) Elige una idea propia, escribe su especificación en un `README.md` y constrúyela en tres fases como los proyectos del curso.

## Ritmo recomendado de repaso espaciado

| Cuándo | Qué repasar |
| --- | --- |
| Cada sesión | 10 minutos: dos ejercicios de semanas anteriores |
| Cada fin de semana | Un reto mixto del nivel que corresponda |
| Cada dos semanas | Rehacer un proyecto pequeño sin mirar tu solución |
| Al final del curso | La `autoevaluacion_final.md` y los 10 ejercicios que más te costaron |
