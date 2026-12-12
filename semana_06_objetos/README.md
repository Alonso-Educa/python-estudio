# Semana 06 · Programación orientada a objetos

**Objetivo:** modelar problemas con clases y objetos: atributos, métodos, herencia, propiedades y métodos especiales.

**Teoría de referencia:** sección 11 (Programación orientada a objetos).

## Qué debes dominar al terminar

- [ ] Escribir una clase con `__init__`, atributos y métodos, y crear objetos.
- [ ] Explicar la diferencia entre atributo de instancia y de clase.
- [ ] Usar `__str__` y `__repr__` para mostrar objetos legibles.
- [ ] Proteger atributos con `_privado` y `@property` (con validación en el *setter*).
- [ ] Usar `@classmethod` y `@staticmethod` y saber cuándo conviene cada uno.
- [ ] Aplicar herencia, `super()`, polimorfismo y clases abstractas (`abc`).
- [ ] Sobrecargar operadores y comparaciones (`__eq__`, `__lt__`, `__add__`, `__len__`...).
- [ ] Elegir entre herencia y composición.
- [ ] Usar `@dataclass` para clases de datos.
- [ ] Convertir objetos a diccionario/JSON y viceversa.

## Plan de la semana (aprox. 1 hora por sesión, 5 sesiones)

| Sesión | Qué hacer |
| --- | --- |
| 1 | Lee la sección 11 de la chuleta. Ejecuta `apuntes/01_clases_basicas.py`. |
| 2 | Ejecuta `apuntes/02_herencia_y_dataclass.py`. Haz los ejercicios 1 a 10 (clases básicas). |
| 3 | Ejercicios 11 a 20 (herencia, polimorfismo y métodos especiales). |
| 4 | Ejercicios 21 a 30 (diseño, dataclass y retos). Lee `apuntes/errores_y_trucos.md`. |
| 5 | Proyecto: `proyecto/ENUNCIADO.md`. Hazlo por fases y sube el resultado a GitHub. |

Si un día te sobra tiempo, haz ejercicios extra de `ejercicios/ejercicios.md` o un reto de `../repaso_continuo/retos_mixtos.md`.

## Repaso espaciado (10 min al empezar cada sesión)

Antes de empezar, rehaz **sin mirar la chuleta** dos ejercicios de la semana 05 (elige uno que te costara y otro al azar). Si lo haces sin fallar, pasa al contenido nuevo; si fallas, apunta el motivo en `docs/registro_de_progreso.md`.

## Archivos de esta carpeta

- `apuntes/`: material para leer y ejecutar.
  - `01_clases_basicas.py`: clases, atributos, métodos, `__str__`, propiedades, `classmethod` y `staticmethod`.
  - `02_herencia_y_dataclass.py`: herencia, polimorfismo, clases abstractas, composición, métodos especiales y `dataclass`.
  - `errores_y_trucos.md`: `self`, atributos de clase mutables y cuándo usar herencia.
- `ejercicios/ejercicios.md`: batería de ejercicios. Crea cada solución en `ejercicios/` con el nombre indicado.
- `proyecto/ENUNCIADO.md`: proyecto de cierre: **Biblioteca con préstamos**.

## Criterio de superación

Pasas a la semana siguiente cuando:

1. Has marcado todos los puntos de «Qué debes dominar».
2. Has hecho al menos **todos los ejercicios Básicos y la mitad de los Medios**.
3. El proyecto cumple los requisitos mínimos de su enunciado y está subido a GitHub.
4. Puedes rehacer, sin ayuda, tres ejercicios elegidos al azar.
