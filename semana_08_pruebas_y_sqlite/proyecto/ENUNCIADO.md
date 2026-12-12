# Proyecto 8 (final) · Gestor de alumnos con base de datos y tests

## Objetivo

Es el mismo tipo de aplicación CRUD (crear, leer, actualizar y borrar) que ya conoces de otros lenguajes, pero en Python y bien construida: separada en capas, con base de datos SQLite, excepciones propias y una batería de pruebas. Debe parecerse a un proyecto «de verdad».

**Qué practicas:** todo lo del curso: funciones, módulos, clases, excepciones, ficheros, `sqlite3`, `pytest`, tipado, `logging` y estructura de proyecto.

## Estructura a crear

```
proyecto/
├── ENUNCIADO.md
├── README.md                     ← cómo instalar, ejecutar y probar
├── requirements.txt              ← pytest
├── gestor/
│   ├── __init__.py
│   ├── modelos.py                ← dataclass Alumno, Curso
│   ├── excepciones.py            ← errores propios
│   ├── base_datos.py             ← conexión y creación de tablas
│   ├── repositorio.py            ← consultas (CRUD) parametrizadas
│   ├── servicio.py               ← reglas de negocio (validaciones, informes)
│   └── cli.py                    ← menú de consola
├── main.py                       ← punto de entrada
├── datos/                        ← escuela.db (en .gitignore)
└── tests/
    ├── test_repositorio.py
    └── test_servicio.py
```

> Para que `pytest` encuentre el paquete `gestor`, ejecuta las pruebas desde la carpeta `proyecto/` (o añade un archivo `conftest.py` vacío en esa carpeta).

## Modelo de datos

```sql
CREATE TABLE IF NOT EXISTS cursos (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS alumnos (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre   TEXT NOT NULL,
    email    TEXT UNIQUE,
    nota     REAL CHECK (nota BETWEEN 0 AND 10),
    curso_id INTEGER NOT NULL REFERENCES cursos(id)
);
```

## Requisitos mínimos (Fase 1)

1. `base_datos.py`: función `conectar(ruta)` como gestor de contexto (`commit` / `rollback`) con claves foráneas activadas.
2. `repositorio.py`: `crear_alumno`, `obtener_alumno`, `listar_alumnos`, `actualizar_alumno`, `borrar_alumno`. Todas con consultas parametrizadas.
3. `modelos.py`: `Alumno` y `Curso` como `dataclass` con anotaciones de tipo.
4. `servicio.py`: valida nombre no vacío, email con formato válido y nota entre 0 y 10, y lanza excepciones propias (`AlumnoNoEncontrado`, `DatosInvalidos`, `EmailDuplicado`).
5. `cli.py` y `main.py`: menú de consola con las cinco operaciones.
6. **Mínimo 12 pruebas** con `pytest` que usen una base de datos `:memory:`.

## Fase 2 · Mejoras

- Búsqueda por nombre (`LIKE` con parámetros) y filtro por curso.
- Informe por curso: número de alumnos, nota media, máxima y mínima (`GROUP BY` + `JOIN`).
- Importar alumnos desde un CSV y exportar a CSV (validando cada fila y contando errores).
- Registro de operaciones con `logging` en `datos/actividad.log`.
- Pruebas de las excepciones con `pytest.raises` y de los informes con `parametrize`.

## Fase 3 · Extensiones opcionales

- Migración: script que traslade tus datos desde un JSON antiguo a SQLite.
- Cobertura de pruebas superior al 85 % con `pytest-cov`.
- Interfaz alternativa con `argparse` o una pequeña interfaz gráfica con `tkinter`.
- Copia de seguridad: comando que duplique `escuela.db` con la fecha en el nombre.
- Documentación: un diagrama de capas en el `README.md` y un apartado «Decisiones de diseño».

## Cómo sabes que está terminado

- `cli.py` no contiene SQL; `repositorio.py` no contiene `print` ni `input`.
- No hay ninguna consulta construida con f-strings con datos de usuario.
- Todas las pruebas pasan desde cero (borra `datos/` y ejecútalas).
- Un compañero puede clonar el repositorio, seguir el `README.md` y ejecutarlo.
- Puedes explicar cada módulo en un minuto y por qué está separado así.

## Cierre del plan

Rellena `../autoevaluacion_final.md`. Lo que no puedas marcar es tu plan de repaso. Después elige un proyecto personal (ver el último apartado de ese archivo) y construye algo real: eso consolida lo aprendido mejor que cualquier ejercicio.
