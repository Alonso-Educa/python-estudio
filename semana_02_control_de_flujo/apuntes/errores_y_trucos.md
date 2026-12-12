# Errores típicos y trucos · Semana 2

## Errores que vas a ver

| Problema | Causa | Arreglo |
| --- | --- | --- |
| `if x = 5:` da `SyntaxError` | `=` asigna, `==` compara | `if x == 5:` |
| `if x == 1 or 2:` siempre es verdadero | `2` es verdadero por sí solo | `if x == 1 or x == 2:` o `if x in (1, 2):` |
| Bucle `while` que no termina | La variable de la condición no cambia | Actualízala dentro del bucle o usa `break` |
| `range(1, 10)` no llega al 10 | El final no se incluye | `range(1, 11)` |
| Pirámide descentrada | Cálculo de espacios | `" " * (n - fila)` y revisa con n = 3 |
| `else` sin sangría correcta | `IndentationError` | El `else` va al nivel del `if` |
| Modificar la lista que recorres | Saltos o elementos omitidos | Recorre una copia o construye una nueva |
| Acumulador mal inicializado | Resultado erróneo | Sumas empiezan en `0`, productos en `1` |

## Trucos

- Convierte `while True:` + `break` en tu patrón de validación: pide, comprueba, sal si es válido.
- `for i, x in enumerate(lista, start=1)` evita llevar un contador a mano.
- Usa `for _ in range(n):` cuando no necesites la variable.
- Un `for ... else` ejecuta el `else` solo si el bucle terminó sin `break`: útil para comprobar primos.
- Si un bucle no parece funcionar, imprime la variable de control en cada vuelta o ponle un punto de interrupción.
- Si un `while` se queda colgado en VS Code, detén el programa con `Ctrl+C` o el cuadrado rojo del depurador.
- Prefiere condiciones positivas y claras: `if es_valido:` mejor que `if not no_es_valido:`.

## Autotest

1. ¿Cuántas veces se ejecuta `for i in range(2, 10, 3):`? ¿Con qué valores?
2. ¿Qué imprime `for i in range(3): print(i * "*")`?
3. ¿Qué diferencia hay entre `break` y `continue`?
4. ¿Qué valor final tiene `n` tras `n = 0` y `while n < 5: n += 2`?
5. Escribe un `for ... else` que diga si 17 es primo.

Respuestas: 1) 3 veces: 2, 5, 8; 2) una línea vacía, `*`, `**`; 3) `break` sale del bucle, `continue` salta a la siguiente vuelta; 4) `6`.
