# Semana 05 · Ficheros, módulos y librería estándar

**Objetivo:** guardar y recuperar datos de ficheros (texto, CSV y JSON), dividir el código en módulos propios y aprovechar la librería estándar.

**Teoría de referencia:** secciones 9 (Ficheros, CSV y JSON) y 10 (Módulos y paquetes).

## Qué debes dominar al terminar

- [ ] Leer y escribir ficheros de texto con `with open(...)` y codificación `utf-8`.
- [ ] Distinguir los modos `r`, `w` y `a`, y saber cuándo se pierde información.
- [ ] Leer y escribir CSV con `csv.reader`, `csv.DictReader` y `csv.writer`.
- [ ] Guardar y cargar estructuras con `json.dump`/`json.load`.
- [ ] Manejar rutas con `pathlib.Path` (existe, crear, listar, unir).
- [ ] Dividir un programa en módulos y usar `if __name__ == "__main__":`.
- [ ] Usar con soltura `datetime`, `random`, `collections`, `re` e `itertools`.
- [ ] Crear un paquete propio con `__init__.py`.

## Plan de la semana (aprox. 1 hora por sesión, 5 sesiones)

| Sesión | Qué hacer |
| --- | --- |
| 1 | Lee la sección 9 de la chuleta. Ejecuta `apuntes/01_ficheros_json_csv.py` y observa los ficheros que crea en una carpeta temporal. |
| 2 | Lee la sección 10. Ejecuta `apuntes/02_modulos_y_libreria_estandar.py`. Haz los ejercicios 1 a 10 (texto). |
| 3 | Ejercicios 11 a 22 (CSV, JSON y rutas). |
| 4 | Ejercicios 23 a 32 (módulos y librería estándar). Lee `apuntes/errores_y_trucos.md`. |
| 5 | Proyecto: `proyecto/ENUNCIADO.md`. Hazlo por fases y sube el resultado a GitHub. |

Si un día te sobra tiempo, haz ejercicios extra de `ejercicios/ejercicios.md` o un reto de `../repaso_continuo/retos_mixtos.md`.

## Repaso espaciado (10 min al empezar cada sesión)

Antes de empezar, rehaz **sin mirar la chuleta** dos ejercicios de la semana 04 (elige uno que te costara y otro al azar). Si lo haces sin fallar, pasa al contenido nuevo; si fallas, apunta el motivo en `docs/registro_de_progreso.md`.

## Archivos de esta carpeta

- `apuntes/`: material para leer y ejecutar.
  - `01_ficheros_json_csv.py`: texto, CSV, JSON y `pathlib` sobre una carpeta temporal (no ensucia tu repo).
  - `02_modulos_y_libreria_estandar.py`: módulos, `datetime`, `random`, `collections`, `re`, `itertools` y `logging`.
  - `errores_y_trucos.md`: rutas, codificación, modos de apertura y errores de importación.
- `ejercicios/ejercicios.md`: batería de ejercicios. Crea cada solución en `ejercicios/` con el nombre indicado.
- `proyecto/ENUNCIADO.md`: proyecto de cierre: **Lista de tareas persistente**.

## Criterio de superación

Pasas a la semana siguiente cuando:

1. Has marcado todos los puntos de «Qué debes dominar».
2. Has hecho al menos **todos los ejercicios Básicos y la mitad de los Medios**.
3. El proyecto cumple los requisitos mínimos de su enunciado y está subido a GitHub.
4. Puedes rehacer, sin ayuda, tres ejercicios elegidos al azar.
