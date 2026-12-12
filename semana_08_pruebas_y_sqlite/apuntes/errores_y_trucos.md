# Errores típicos y trucos · Semana 8

## Errores que vas a ver

| Problema | Causa | Arreglo |
| --- | --- | --- |
| `pytest` no encuentra mis pruebas | Archivo o función sin prefijo `test` | `test_algo.py` y funciones `test_...` |
| `ModuleNotFoundError` al importar mi módulo en una prueba | `pytest` no sabe dónde está el módulo | Deja la prueba junto al módulo o usa una estructura `src/` con `pip install -e .` |
| `sqlite3.OperationalError: no such table` | La tabla no existe en esa base de datos | Ejecuta primero `CREATE TABLE IF NOT EXISTS`; revisa la ruta del `.db` |
| `sqlite3.ProgrammingError: Incorrect number of bindings` | Número de `?` distinto al de parámetros | Cuenta `?` y valores; un solo parámetro es `(valor,)` |
| Los cambios no aparecen al reabrir la base | Falta `commit()` | `conn.commit()` o `with conn:` |
| `sqlite3.IntegrityError: FOREIGN KEY constraint failed` | Clave foránea inexistente | Inserta primero el registro padre |
| `database is locked` | Otra conexión abierta con escritura | Cierra conexiones (`conn.close()`) y usa `with` |
| Fixtures que se estropean entre pruebas | Estado compartido | Cada prueba debe crear sus datos (la *fixture* se ejecuta por prueba) |
| Pruebas que dependen del orden | Estado global | Hazlas independientes |

## Trucos

- Una buena prueba tiene tres partes: **preparar**, **ejecutar**, **comprobar**.
- Prueba los **bordes**: vacío, un elemento, cero, negativos, valores enormes, texto con tildes.
- Un nombre de prueba claro documenta el comportamiento: `test_retirar_mas_del_saldo_lanza_error`.
- En SQLite, `:memory:` crea una base temporal que desaparece al cerrar: ideal para pruebas.
- `conn.execute("SELECT ...").fetchall()` para pocos datos; un bucle sobre el cursor para muchos.
- Nunca construyas SQL con f-strings ni con `+` si interviene un dato externo. Los **nombres de tablas y columnas** no se pueden parametrizar: valida esos contra una lista fija.
- `pytest -x` se detiene en el primer fallo; `pytest -k nombre` ejecuta solo las pruebas que coincidan; `pytest -v` es más detallado.
- Si no tienes terminal, en VS Code abre el panel **Pruebas** (matraz) y configura `pytest`: ejecuta las pruebas con un botón.
- Una prueba que nunca falla no demuestra nada. Rómpe el código a propósito para comprobar que la prueba lo detecta.

## Autotest

1. ¿Qué tres partes tiene una prueba?
2. ¿Cómo compruebas con `pytest` que una función lanza `ValueError`?
3. ¿Por qué es peligroso `f"SELECT * FROM u WHERE nombre = '{nombre}'"`?
4. ¿Qué hace `with conn:` en `sqlite3`?
5. ¿Qué significa `PRAGMA foreign_keys = ON`?

Respuestas: 1) preparar, ejecutar, comprobar; 2) `with pytest.raises(ValueError):`; 3) permite inyección SQL; 4) confirma con `commit` si todo va bien y hace `rollback` si hay una excepción; 5) activa el control de claves foráneas, que SQLite no aplica por defecto.
