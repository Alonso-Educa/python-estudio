# Proyecto 3 · Agenda de contactos

## Objetivo

Una agenda de consola con menú, donde los datos viven en memoria mientras el programa está abierto (en la semana 5 aprenderás a guardarlos en un fichero).

**Qué practicas:** diccionarios anidados, listas, conjuntos, comprensiones, ordenación, búsqueda y menús con bucles.

## Archivo a crear

`proyecto/agenda.py`

## Modelo de datos

Una agenda es un diccionario que asocia un `id` entero con un contacto:

```python
agenda = {
    1: {"nombre": "Ana Pérez", "telefonos": ["600111222"], "email": "ana@correo.es", "etiquetas": {"trabajo", "amigos"}},
    2: {"nombre": "Luis Gómez", "telefonos": ["611222333", "922000111"], "email": "", "etiquetas": set()},
}
```

## Requisitos mínimos (Fase 1)

Un menú con estas opciones:

1. **Añadir contacto:** nombre (obligatorio), uno o varios teléfonos, email opcional.
2. **Listar contactos:** ordenados por nombre sin importar mayúsculas, con formato legible.
3. **Buscar:** por texto contenido en el nombre, sin importar mayúsculas.
4. **Eliminar contacto:** por id, con confirmación.
5. **Salir.**

Validaciones: nombre no vacío, teléfonos de 9 dígitos, id existente al borrar. No se aceptan teléfonos repetidos dentro del mismo contacto.

## Fase 2 · Mejoras

- **Editar contacto:** cambiar nombre, añadir o quitar teléfonos y modificar el email.
- **Etiquetas:** añadir etiquetas (conjuntos) y filtrar contactos por una etiqueta.
- **Búsqueda por teléfono:** encuentra el contacto dado un número o parte de él.
- **Estadísticas:** número de contactos, contactos sin email, teléfono más repetido entre contactos y etiqueta más usada (usa `Counter`).

## Fase 3 · Extensiones opcionales

- **Duplicados:** detecta contactos con el mismo nombre ignorando mayúsculas y tildes, y ofrece fusionarlos.
- **Agrupar por inicial:** muestra la agenda agrupada por la primera letra del nombre (`defaultdict(list)`).
- **Datos de ejemplo:** al arrancar, carga 6 contactos de prueba mediante una comprensión o un bucle.

## Cómo sabes que está terminado

- Puedes añadir, buscar y borrar contactos sin que el programa falle.
- El código está separado en funciones pequeñas (aunque las veas a fondo en la semana 4, ya puedes usarlas): `mostrar_menu()`, `anadir_contacto(agenda)`, `buscar(agenda, texto)`...
- Hay un `README.md` con capturas de ejemplo de salida.

## Pistas

- Para generar ids: `max(agenda, default=0) + 1`.
- `sorted(agenda.items(), key=lambda par: par[1]["nombre"].lower())` ordena por nombre.
- Para validar teléfonos: `telefono.isdigit() and len(telefono) == 9`.
