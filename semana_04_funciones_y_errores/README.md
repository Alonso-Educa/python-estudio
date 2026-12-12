# Semana 04 · Funciones y excepciones

**Objetivo:** organizar el código en funciones reutilizables y hacer programas que no se rompen ante entradas o situaciones inesperadas.

**Teoría de referencia:** secciones 7 (Funciones) y 8 (Errores y excepciones).

## Qué debes dominar al terminar

- [ ] Definir funciones con parámetros, valores por defecto, `*args` y `**kwargs`.
- [ ] Devolver uno o varios valores y distinguir `return` de `print`.
- [ ] Explicar el ámbito local y global, y por qué conviene evitar `global`.
- [ ] Pasar funciones como argumentos y usar `lambda`, `map`, `filter` y `sorted(key=...)`.
- [ ] Escribir funciones recursivas sencillas con caso base.
- [ ] Documentar con docstrings.
- [ ] Usar `try/except/else/finally` con excepciones concretas.
- [ ] Lanzar excepciones con `raise` y crear excepciones propias.
- [ ] Comprobar tus funciones con `assert`.

## Plan de la semana (aprox. 1 hora por sesión, 5 sesiones)

| Sesión | Qué hacer |
| --- | --- |
| 1 | Lee la sección 7 de la chuleta. Ejecuta `apuntes/01_funciones.py`. |
| 2 | Lee la sección 8. Ejecuta `apuntes/02_excepciones.py`. Haz los ejercicios 1 a 10. |
| 3 | Ejercicios 11 a 20 (funciones avanzadas y recursividad). |
| 4 | Ejercicios 21 a 30 (excepciones y mini pruebas). Lee `apuntes/errores_y_trucos.md`. |
| 5 | Proyecto: `proyecto/ENUNCIADO.md`. Hazlo por fases y sube el resultado a GitHub. |

Si un día te sobra tiempo, haz ejercicios extra de `ejercicios/ejercicios.md` o un reto de `../repaso_continuo/retos_mixtos.md`.

## Repaso espaciado (10 min al empezar cada sesión)

Antes de empezar, rehaz **sin mirar la chuleta** dos ejercicios de la semana 03 (elige uno que te costara y otro al azar). Si lo haces sin fallar, pasa al contenido nuevo; si fallas, apunta el motivo en `docs/registro_de_progreso.md`.

## Archivos de esta carpeta

- `apuntes/`: material para leer y ejecutar.
  - `01_funciones.py`: parámetros, retornos, ámbito, `*args`, `**kwargs`, `lambda` y recursividad.
  - `02_excepciones.py`: `try/except/else/finally`, `raise`, excepciones propias y `assert`.
  - `errores_y_trucos.md`: valores por defecto mutables, `print` frente a `return` y mensajes de error útiles.
- `ejercicios/ejercicios.md`: batería de ejercicios. Crea cada solución en `ejercicios/` con el nombre indicado.
- `proyecto/ENUNCIADO.md`: proyecto de cierre: **Gestor de notas**.

## Criterio de superación

Pasas a la semana siguiente cuando:

1. Has marcado todos los puntos de «Qué debes dominar».
2. Has hecho al menos **todos los ejercicios Básicos y la mitad de los Medios**.
3. El proyecto cumple los requisitos mínimos de su enunciado y está subido a GitHub.
4. Puedes rehacer, sin ayuda, tres ejercicios elegidos al azar.
