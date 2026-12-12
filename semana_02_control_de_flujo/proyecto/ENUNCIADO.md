# Proyecto 2 · Adivina el número

## Objetivo

Un juego de consola donde el ordenador elige un número secreto y el jugador intenta adivinarlo con pistas.

**Qué practicas:** `while`, `if/elif/else`, validación de entradas, `random`, menús y acumuladores.

## Archivo a crear

`proyecto/adivina.py`

## Requisitos mínimos (Fase 1)

1. El programa elige un número aleatorio entre 1 y 100 (`random.randint`).
2. El jugador tiene un máximo de **7 intentos**.
3. Tras cada intento, indica si el secreto es **mayor** o **menor**, y cuántos intentos quedan.
4. La entrada se valida: si no es un número entero entre 1 y 100, no gasta intento y se vuelve a pedir.
5. Al terminar muestra si ganó o perdió y cuál era el número.

Ejemplo:

```
He pensado un número entre 1 y 100. Tienes 7 intentos.
Intento 1: 50
Más alto. Te quedan 6 intentos.
Intento 2: 75
Más bajo. Te quedan 5 intentos.
...
¡Acertaste en 5 intentos!
```

## Fase 2 · Mejoras

- **Niveles de dificultad:** fácil (1-50, 10 intentos), normal (1-100, 7) y difícil (1-500, 9). El jugador elige al inicio.
- **Jugar de nuevo:** al acabar, pregunta si quiere otra partida.
- **Estadísticas de la sesión:** partidas jugadas, ganadas, media de intentos en las ganadas y mejor partida (menos intentos).

## Fase 3 · Extensiones opcionales

- Pista extra: tras el intento 4 indica si el número es par o impar, y tras el 6 si es múltiplo de 5.
- Puntuación: `puntos = 100 - 10 * (intentos_usados - 1)` y ranking de la sesión con los tres mejores.
- Modo inverso: piensa tú un número y el ordenador lo adivina con búsqueda binaria; el usuario responde «mayor», «menor» o «correcto».

## Cómo sabes que está terminado

- Ninguna entrada absurda (letras, vacío, negativos) rompe el programa.
- Puedes jugar varias partidas seguidas sin reiniciar.
- Las funciones de ayuda (por ejemplo `pedir_numero(minimo, maximo)`) hacen que `main()` se lea casi como una frase. Aún no has visto funciones en profundidad: si quieres, hazlo en bloques sencillos y vuelve a refactorizar en la semana 4.

## Pistas

- `import random` y `random.randint(1, 100)`.
- Para validar: `while True:` + `try/except ValueError` (o `isdigit`) + `break`.
- Lleva un contador de intentos y una variable `acertado = False`.
