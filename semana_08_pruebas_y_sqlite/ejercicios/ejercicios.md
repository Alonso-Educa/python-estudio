# Batería de ejercicios · Semana 08 · Pruebas, SQLite y calidad

**Cómo usarla**

- Crea un archivo por ejercicio en esta carpeta, con el nombre indicado (por ejemplo `ej01_hola.py`).
- Empieza todos con la plantilla de `plantillas/ejercicio.py` (función `main()` y bloque `if __name__ == "__main__":`).
- Niveles: **Básico** (aplicar lo visto), **Medio** (combinar varias ideas), **Reto** (requiere pensar el algoritmo).
- Marca la casilla cuando funcione **y** lo hayas probado con al menos tres entradas distintas, incluida una rara (vacío, cero, negativo...).
- No hace falta hacerlos todos de golpe: son una cantera. Si quieres más, rehaz los que fallaste días después.

**Consejo de la semana:** no ejecutes una consulta con datos del usuario pegados con f-strings. Usa siempre `?` y una tupla de parámetros. Es la regla de seguridad más importante de esta semana.

## Bloque A · Pruebas con pytest

- [ ] **01** · `ej01_test_es_par.py` · *Básico* · Escribe `es_par` y un `test_es_par.py` con tres pruebas (par, impar, cero).
- [ ] **02** · `ej02_test_parametrizado.py` · *Medio* · Reescribe el ejercicio anterior con `@pytest.mark.parametrize` y una tabla de casos.
- [ ] **03** · `ej03_test_excepciones.py` · *Medio* · Prueba con `pytest.raises` una función `dividir` que lance `ZeroDivisionError`, y comprueba el mensaje con `match=`.
- [ ] **04** · `ej04_test_fixture.py` · *Medio* · Crea una *fixture* que devuelva una `CuentaBancaria` con saldo 100 y úsala en tres pruebas independientes.
- [ ] **05** · `ej05_test_cuenta.py` · *Medio* · Escribe al menos 8 pruebas para tu clase `CuentaBancaria` de la semana 6 (ingresar, retirar, errores y bordes).
- [ ] **06** · `ej06_test_semana4.py` · *Medio* · Escribe pruebas para cinco funciones de la semana 4 y encuentra al menos un fallo (¡si no, añade casos raros hasta encontrarlo!).
- [ ] **07** · `ej07_tdd_slugify.py` · *Reto* · Practica TDD: primero las pruebas de `slugify("Hola, Mundo!")` → `hola-mundo` (tildes, espacios múltiples, símbolos); después el código.
- [ ] **08** · `ej08_cobertura.py` · *Medio* · Con `pytest --cov` (instala `pytest-cov`) mide la cobertura de uno de tus módulos y añade pruebas para las líneas sin cubrir.

## Bloque B · SQLite

- [ ] **09** · `ej09_crear_bd.py` · *Básico* · Crea una base de datos `escuela.db` con la tabla `alumnos(id, nombre, curso, nota)` y comprueba que la tabla existe.
- [ ] **10** · `ej10_insertar.py` · *Básico* · Inserta cinco alumnos con consultas **parametrizadas** (`?`) y `executemany`.
- [ ] **11** · `ej11_consultar.py` · *Básico* · Muestra todos los alumnos, el alumno con id 3 (`fetchone`) y los de un curso (`WHERE`).
- [ ] **12** · `ej12_actualizar_borrar.py` · *Básico* · Actualiza la nota de un alumno y borra otro. Muestra `cursor.rowcount` tras cada operación.
- [ ] **13** · `ej13_row_factory.py` · *Medio* · Configura `conn.row_factory = sqlite3.Row` y accede a las columnas por nombre.
- [ ] **14** · `ej14_transaccion.py` · *Medio* · Haz una transferencia entre dos cuentas en una transacción: si falla la segunda actualización, debe deshacerse la primera (`rollback`).
- [ ] **15** · `ej15_claves_foraneas.py` · *Medio* · Crea `cursos(id, nombre)` y `alumnos(..., curso_id)` con `FOREIGN KEY`. Activa `PRAGMA foreign_keys = ON` y comprueba que no puedes insertar un curso inexistente.
- [ ] **16** · `ej16_join.py` · *Medio* · Muestra cada alumno con el nombre de su curso mediante `JOIN`.
- [ ] **17** · `ej17_group_by.py` · *Medio* · Calcula el número de alumnos y la nota media por curso con `GROUP BY`, ordenado por media.
- [ ] **18** · `ej18_inyeccion.py` · *Reto* · Crea una función con una consulta construida con f-string y demuestra una inyección SQL (`' OR '1'='1`). Después arréglala con parámetros.

## Bloque C · Calidad, estructura y retos

- [ ] **19** · `ej19_conexion_contexto.py` · *Medio* · Escribe un gestor de contexto `conectar(ruta)` que abra la conexión, haga `commit` al salir y `rollback` si hay error.
- [ ] **20** · `ej20_migrar_json.py` · *Medio* · Migra los datos de tu proyecto de la semana 5 (JSON) a una tabla SQLite con un script de una sola ejecución.
- [ ] **21** · `ej21_pep8.py` · *Básico* · Revisa uno de tus archivos antiguos con las reglas de PEP 8: nombres, espacios, líneas de más de 79 caracteres. Corrígelo.
- [ ] **22** · `ej22_hints_docstrings.py` · *Medio* · Añade anotaciones de tipo y docstrings a un módulo completo tuyo y abre el archivo en VS Code para comprobar que Pylance no avisa.
- [ ] **23** · `ej23_logging_bd.py` · *Medio* · Registra con `logging` cada operación que haga tu programa sobre la base de datos.
- [ ] **24** · `ej24_configuracion.py` · *Medio* · Lee la configuración (ruta de la BD, modo debug) de un `config.json` y úsala al arrancar.
- [ ] **25** · `ej25_paquete_src.py` · *Medio* · Reorganiza un proyecto tuyo con estructura `src/mi_proyecto/__init__.py`, `tests/` y `README.md`.
- [ ] **26** · `ej26_requirements.py` · *Básico* · Crea un entorno virtual nuevo, instala solo lo necesario, genera `requirements.txt` y comprueba que el proyecto arranca desde cero.
- [ ] **27** · `ej27_refactor_agenda.py` · *Reto* · Reescribe la agenda de contactos de la semana 3 con clases, SQLite y pruebas. Compara con tu versión original.
- [ ] **28** · `ej28_api_publica.py` · *Reto* · Consume una API pública con la librería `requests` (por ejemplo, datos abiertos), guarda los resultados en SQLite y muestra un resumen con `GROUP BY`.
- [ ] **29** · `ej29_proyecto_libre.py` · *Reto* · Diseña, en un documento breve, un proyecto propio que quieras hacer a continuación: qué problema resuelve, qué módulos tendrá y en qué orden lo construirás.
- [ ] **30** · `ej30_bateria_final.py` · *Reto* · Repite, sin mirar nada, diez ejercicios al azar de semanas anteriores y apunta cuáles te han costado.

**Total: 30 ejercicios.**
