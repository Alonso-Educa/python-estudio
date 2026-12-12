# Proyecto 7 · Analizador de registros (logs)

## Objetivo

Un programa que analiza un fichero de registros de un servidor web (potencialmente enorme) sin cargarlo entero en memoria y produce un informe. Combina todo lo avanzado de la semana.

**Qué practicas:** generadores en *pipeline*, decoradores, gestores de contexto, anotaciones de tipo, `re`, `collections.Counter`, `dataclass` y `functools`.

## Estructura a crear

```
proyecto/
├── ENUNCIADO.md
├── generar_log.py       ← genera un fichero de prueba de N líneas
├── analizador.py        ← el análisis (pipeline de generadores)
├── utilidades.py        ← decoradores y gestores de contexto
└── datos/
    └── acceso.log       ← generado por generar_log.py (en .gitignore)
```

## Formato del registro

```
192.168.1.10 - - [12/Dec/2026:10:30:45] "GET /index.html HTTP/1.1" 200 1532
10.0.0.5 - - [12/Dec/2026:10:30:46] "POST /login HTTP/1.1" 401 210
```

Campos: IP, fecha, método, ruta, protocolo, código de estado, bytes.

## Requisitos mínimos (Fase 1)

1. `generar_log.py` crea un fichero con 100 000 líneas aleatorias (IPs, rutas, métodos y estados variados) usando `random`.
2. En `analizador.py`, un *pipeline* de **generadores**:
   - `leer_lineas(ruta)`: lee línea a línea con `with open`.
   - `parsear(lineas)`: convierte cada línea en una `dataclass Peticion` usando una expresión regular y **descarta** las líneas mal formadas.
   - `filtrar(peticiones, **criterios)`: por estado, método o ruta.
3. El informe muestra: total de peticiones, las 5 IPs con más peticiones, las 5 rutas más visitadas, reparto por código de estado y bytes totales transferidos.
4. Todas las funciones públicas tienen **anotaciones de tipo** y docstring.

## Fase 2 · Mejoras

- `@cronometrar` (en `utilidades.py`) para mostrar cuánto tarda cada fase del análisis.
- Gestor de contexto `medir_memoria()` o `temporizador()` que envuelva el análisis completo.
- Informe por hora del día: número de peticiones por hora y la hora punta.
- Errores 4xx y 5xx: lista de rutas con más errores y porcentaje de error sobre el total.
- `@reintentar` sobre la lectura del fichero (por si está bloqueado).

## Fase 3 · Extensiones opcionales

- Detectar IPs sospechosas: más de 20 respuestas 401 o 403.
- Exportar el informe a JSON y a un fichero de texto con formato de tabla.
- Procesar varios ficheros en paralelo simulando la espera con `asyncio.gather`.
- Comparar el consumo de memoria con una versión que haga `lineas = f.readlines()`.

## Cómo sabes que está terminado

- Procesas 100 000 líneas en pocos segundos sin cargar el fichero entero.
- Ninguna línea mal formada rompe el programa.
- Los generadores se pueden encadenar sin conocer el contenido de los otros.
- Con `generar_log.py` puedes crear 1 millón de líneas y el analizador sigue funcionando.

## Pistas

- Expresión regular: `r'(\S+) - - \[(.*?)\] "(\w+) (\S+) (\S+)" (\d{3}) (\d+)'`.
- `Counter.update(generador)` acepta un generador completo.
- `sum(p.bytes for p in peticiones)` no crea ninguna lista intermedia.
