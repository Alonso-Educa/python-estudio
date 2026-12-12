# Proyecto 6 · Biblioteca con préstamos

## Objetivo

Modelar una biblioteca con objetos: materiales (libros y revistas), socios y préstamos. Es el primer proyecto en el que las clases son el eje del programa.

**Qué practicas:** diseño de clases, herencia, composición, propiedades, excepciones propias, `dataclass`, métodos especiales y persistencia con JSON.

## Estructura a crear

```
proyecto/
├── ENUNCIADO.md
├── main.py              ← menú de consola
├── modelos.py           ← clases del dominio
├── excepciones.py       ← excepciones propias
├── biblioteca.py        ← clase Biblioteca (coordina todo)
└── persistencia.py      ← guardar y cargar JSON
```

## Diseño propuesto (puedes cambiarlo si lo justificas)

- `Material` (clase abstracta): `codigo`, `titulo`, `disponible`, y el método abstracto `dias_prestamo()`.
- `Libro(Material)`: `autor`, `paginas`; préstamo de 21 días.
- `Revista(Material)`: `numero`; préstamo de 7 días.
- `Socio`: `numero`, `nombre`, `prestamos_activos` (lista), con un máximo de 3 simultáneos.
- `Prestamo` (`dataclass`): `material`, `socio`, `fecha_prestamo`, `fecha_devolucion=None`.
- `Biblioteca`: catálogos de materiales y socios, historial de préstamos.
- Excepciones: `ErrorBiblioteca` (base), `MaterialNoDisponible`, `LimitePrestamos`, `SocioNoEncontrado`, `MaterialNoEncontrado`.

## Requisitos mínimos (Fase 1)

1. Alta de libros, revistas y socios.
2. `prestar(codigo, numero_socio)`: comprueba disponibilidad y límite del socio; registra la fecha y la fecha prevista de devolución.
3. `devolver(codigo)`: marca el material como disponible y calcula si hay retraso.
4. `buscar(texto)`: por título o autor, sin importar mayúsculas.
5. `__str__` útil en todas las clases, y `__len__` en `Biblioteca` (número de materiales).
6. Menú de consola que use todo lo anterior y capture `ErrorBiblioteca`.

## Fase 2 · Mejoras

- **Multas:** 0,50 € por día de retraso, calculadas al devolver.
- **Listados:** materiales disponibles, prestados con su fecha prevista, y socios con préstamos vencidos.
- **Ordenar y comparar:** implementa `__lt__` en `Material` para ordenar por título.
- **Persistencia:** guardar y cargar todo en `datos/biblioteca.json` con `a_diccionario()` / `desde_diccionario()`.

## Fase 3 · Extensiones opcionales

- **Reservas:** si un material no está disponible, el socio entra en una cola de reservas (usa `deque`).
- **Nuevo tipo de material:** añade `DVD` sin tocar `Biblioteca` (esa es la prueba del polimorfismo bien hecho).
- **Informe:** material más prestado, socio más activo y media de días de préstamo.
- **Pruebas:** 8 `assert` sobre `prestar` y `devolver`.

## Cómo sabes que está terminado

- `Biblioteca` no sabe si trata con un libro o una revista: usa el método `dias_prestamo()` de cada uno.
- Ningún atributo importante se modifica desde fuera sin pasar por un método.
- Se puede cerrar y volver a abrir el programa sin perder datos.
- `README.md` con un diagrama sencillo de las clases (aunque sea en texto).

## Pistas

- `from abc import ABC, abstractmethod`.
- `from datetime import date, timedelta` para fechas y plazos.
- Una `@dataclass` con `field(default_factory=list)` evita compartir listas entre instancias.
