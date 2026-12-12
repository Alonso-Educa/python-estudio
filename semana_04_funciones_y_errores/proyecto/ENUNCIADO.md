# Proyecto 4 · Gestor de notas

## Objetivo

Un programa de consola para gestionar las notas de un grupo de alumnos en varias asignaturas, con informes. Los datos viven en memoria (en la semana 5 los guardarás en un fichero).

**Qué practicas:** funciones pequeñas y puras, diccionarios anidados, excepciones propias, validación y menús.

## Archivo a crear

`proyecto/notas.py` (puedes dividirlo en `logica.py` para las funciones de cálculo y `notas.py` para el menú).

## Modelo de datos

```python
notas = {
    "Ana":  {"Matemáticas": [7.5, 8.0], "Lengua": [6.0]},
    "Luis": {"Matemáticas": [4.0],      "Lengua": [5.5, 7.0]},
}
```

## Requisitos mínimos (Fase 1)

Funciones de lógica (sin `print` ni `input`):

- `anadir_alumno(notas, nombre)`: lanza `AlumnoDuplicado` si ya existe.
- `anadir_nota(notas, alumno, asignatura, nota)`: lanza `AlumnoNoEncontrado` si no existe y `NotaInvalida` si no está entre 0 y 10.
- `media_alumno(notas, alumno)`: media de todas sus notas o `None` si no tiene.
- `media_asignatura(notas, asignatura)`.
- `ranking(notas)`: lista de `(alumno, media)` ordenada de mayor a menor.

Un menú que use esas funciones con estas opciones: añadir alumno, añadir nota, ver ficha de un alumno, ver ranking, salir. El menú captura las excepciones propias y muestra un mensaje claro.

## Fase 2 · Mejoras

- `aprobados(notas, minimo=5)` y `suspensos(notas, minimo=5)` con el mismo criterio.
- Informe por asignatura: media, nota máxima y mínima, y número de aprobados.
- Boletín individual con formato de tabla alineada.
- Calificación textual (suspenso, aprobado, notable, sobresaliente) mediante una función separada.
- Pesos por asignatura: media ponderada con un diccionario `{asignatura: peso}`.

## Fase 3 · Extensiones opcionales

- Pedir nota con `pedir_entero` generalizada a decimales (`pedir_numero`).
- Eliminar una nota o un alumno con confirmación.
- Rellenar datos de ejemplo con una función `datos_de_ejemplo()` para probar rápido.
- Escribir al menos **8 `assert`** al final de `logica.py` (dentro de `if __name__ == "__main__":`) que comprueben tus funciones.

## Cómo sabes que está terminado

- Las funciones de lógica no imprimen ni piden datos.
- Cada excepción propia hereda de una excepción base `ErrorNotas(Exception)`.
- Todas las funciones tienen docstring.
- Un error de entrada del usuario nunca provoca un traceback.

## Pistas

- `class ErrorNotas(Exception): pass` y después `class NotaInvalida(ErrorNotas): pass`.
- `sum(todas) / len(todas)` falla con listas vacías: controla ese caso.
- Para ordenar: `sorted(medias.items(), key=lambda par: par[1], reverse=True)`.
