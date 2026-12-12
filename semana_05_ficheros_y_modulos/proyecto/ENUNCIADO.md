# Proyecto 5 · Lista de tareas persistente

## Objetivo

Un gestor de tareas de consola que **guarda los datos en un fichero JSON** y los recupera al abrir el programa. Es la primera vez que tu programa tendrá memoria entre ejecuciones y que dividirás el código en varios módulos.

**Qué practicas:** ficheros, JSON, `pathlib`, módulos, fechas, excepciones y menús.

## Estructura a crear

```
proyecto/
├── ENUNCIADO.md
├── main.py              ← menú e interacción con el usuario
├── tareas.py            ← lógica: crear, completar, borrar, filtrar
├── almacenamiento.py    ← cargar y guardar JSON
└── datos/
    └── tareas.json      ← se crea al ejecutar (añádelo al .gitignore si quieres)
```

## Modelo de datos

```json
[
  {
    "id": 1,
    "titulo": "Preparar ejercicios de Python",
    "prioridad": "alta",
    "fecha_limite": "2026-12-20",
    "completada": false,
    "creada": "2026-12-12T10:30:00"
  }
]
```

## Requisitos mínimos (Fase 1)

1. **Cargar** las tareas al arrancar. Si el fichero no existe o está vacío, empieza con una lista vacía sin error.
2. **Guardar** automáticamente tras cada cambio.
3. Menú: añadir tarea, listar tareas, marcar como completada, borrar, salir.
4. Listado ordenado por fecha límite, mostrando las vencidas con un aviso.
5. Validaciones: título no vacío, prioridad entre `alta`, `media` y `baja`, fecha válida (`datetime.strptime`).

## Fase 2 · Mejoras

- Filtros: pendientes, completadas, por prioridad, vencidas y de los próximos 7 días.
- Buscar tareas por texto en el título.
- Editar una tarea existente.
- Contadores en el menú: «Pendientes: 4 · Vencidas: 1».
- Copia de seguridad automática: antes de guardar, copia el fichero anterior a `datos/copia_tareas.json`.

## Fase 3 · Extensiones opcionales

- Exportar las tareas a CSV (`tareas.csv`) y también importar desde CSV.
- Informe en texto (`informe.txt`) con totales por prioridad y la tarea más antigua sin completar.
- Registro de actividad con `logging` en `datos/actividad.log`.
- Pruebas con `assert` para las funciones de `tareas.py`.

## Cómo sabes que está terminado

- Cierras el programa, lo abres otra vez y las tareas siguen ahí.
- `tareas.py` no usa `input` ni `print`; `main.py` no manipula JSON directamente.
- Si el JSON está corrupto, el programa avisa y no pierde la copia anterior.
- Las rutas funcionan sin importar desde dónde ejecutes el programa (`Path(__file__).parent`).

## Pistas

- `json.load` falla con fichero vacío: captura `json.JSONDecodeError`.
- Para ids nuevos: `max((t["id"] for t in tareas), default=0) + 1`.
- Para fechas: `datetime.strptime(texto, "%Y-%m-%d").date()` y `date.today()`.
