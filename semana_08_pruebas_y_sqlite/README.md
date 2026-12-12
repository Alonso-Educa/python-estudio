# Semana 08 · Pruebas, SQLite y calidad de código

**Objetivo:** escribir código que se pueda comprobar automáticamente, guardar datos en una base de datos real y cerrar el plan con un proyecto completo.

**Teoría de referencia:** sección 13 (Pruebas y buenas prácticas) y repaso general de las secciones 1 a 12.

## Qué debes dominar al terminar

- [ ] Escribir pruebas con `pytest`: `assert`, `pytest.raises`, `parametrize` y *fixtures*.
- [ ] Practicar TDD: escribir primero la prueba y después el código.
- [ ] Crear una base de datos SQLite con `sqlite3`: tablas, `INSERT`, `SELECT`, `UPDATE` y `DELETE`.
- [ ] Usar **siempre consultas parametrizadas** y explicar la inyección SQL.
- [ ] Manejar transacciones con `commit`/`rollback` y `with conn:`.
- [ ] Relacionar tablas con claves foráneas y `JOIN`; usar `GROUP BY`.
- [ ] Seguir PEP 8, escribir docstrings y anotaciones de tipo.
- [ ] Estructurar un proyecto con paquete, `requirements.txt` y `README.md`.

## Plan de la semana (aprox. 1 hora por sesión, 5 sesiones)

| Sesión | Qué hacer |
| --- | --- |
| 1 | Lee la sección 13 de la chuleta. Ejecuta `apuntes/01_sqlite3.py` y lee `apuntes/02_pytest_ejemplo/`. |
| 2 | Instala `pytest` (en VS Code: paleta de comandos → «Python: Configure Tests», o `pip install pytest` en el entorno virtual). Ejercicios 1 a 10 (pruebas y SQLite). |
| 3 | Ejercicios 11 a 20 (SQLite avanzado y seguridad). |
| 4 | Ejercicios 21 a 30 (calidad, estructura y retos). Lee `apuntes/errores_y_trucos.md`. Haz la `autoevaluacion_final.md` y apunta lo que debas reforzar. |
| 5 | Proyecto final: `proyecto/ENUNCIADO.md`. Hazlo por fases y sube el resultado a GitHub. |

Si un día te sobra tiempo, haz ejercicios extra de `ejercicios/ejercicios.md` o un reto de `../repaso_continuo/retos_mixtos.md`.

## Repaso espaciado (10 min al empezar cada sesión)

Antes de empezar, rehaz **sin mirar la chuleta** dos ejercicios de la semana 07 (elige uno que te costara y otro al azar). Si lo haces sin fallar, pasa al contenido nuevo; si fallas, apunta el motivo en `docs/registro_de_progreso.md`.

## Archivos de esta carpeta

- `apuntes/`: material para leer y ejecutar.
  - `01_sqlite3.py`: crear tablas, consultas parametrizadas, transacciones, `JOIN`, `GROUP BY` y la inyección SQL (en memoria, no crea ficheros).
  - `02_pytest_ejemplo/`: un módulo `calculos.py` con su `test_calculos.py` como modelo de pruebas con `pytest`.
  - `errores_y_trucos.md`: errores típicos con `pytest` y `sqlite3`, y trucos de estilo.
- `ejercicios/ejercicios.md`: batería de ejercicios. Crea cada solución en `ejercicios/` con el nombre indicado.
- `autoevaluacion_final.md`: lista de comprobación de todo el curso y propuesta de pruebas finales.
- `proyecto/ENUNCIADO.md`: proyecto de cierre: **Gestor de alumnos con base de datos y tests**.

## Criterio de superación

Pasas a la semana siguiente cuando:

1. Has marcado todos los puntos de «Qué debes dominar».
2. Has hecho al menos **todos los ejercicios Básicos y la mitad de los Medios**.
3. El proyecto cumple los requisitos mínimos de su enunciado y está subido a GitHub.
4. Puedes rehacer, sin ayuda, tres ejercicios elegidos al azar.
