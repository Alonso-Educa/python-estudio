# Errores típicos y trucos · Semana 1

## Errores que vas a ver

| Código | Error | Causa | Arreglo |
| --- | --- | --- | --- |
| `edad = input("Edad: ")` y luego `edad + 1` | `TypeError` | `input` devuelve texto | `int(input(...))` |
| `print("Hola" nombre)` | `SyntaxError` | Falta una coma o un `+` | `print("Hola", nombre)` |
| `Print("hola")` | `NameError` | Python distingue mayúsculas | `print` |
| `int("3.5")` | `ValueError` | `int` no acepta decimales en texto | `int(float("3.5"))` |
| `x = 5` y después `X` | `NameError` | Mayúsculas distintas | Mismo nombre exacto |
| `"abc"[3]` | `IndexError` | Posición fuera de rango | Máximo `len(s) - 1` |
| `s[0] = "x"` | `TypeError` | Las cadenas no se modifican | Crear una cadena nueva |

## Trucos

- `print(type(x))` y `print(repr(x))` resuelven la mitad de las dudas: te enseñan qué tienes realmente.
- `5 / 2` da `2.5`; `5 // 2` da `2`. Usa `//` cuando necesites enteros.
- Los decimales no son exactos: `0.1 + 0.2` no es `0.3`. Redondea al mostrar (`:.2f`) o compara con `math.isclose`.
- `round(2.5)` da `2` (redondea al par). Si quieres el redondeo escolar, suma 0,5 y usa `int`, o `Decimal`.
- Una f-string puede llevar expresiones: `f"{a} + {b} = {a + b}"`.
- `f"{x=}"` imprime nombre y valor: perfecto para depurar.
- Para partir líneas largas, usa paréntesis; no hace falta `\`.

## Autotest (contesta sin ejecutar y luego comprueba)

1. ¿Qué imprime `print(7 // 2, 7 % 2, -7 // 2)`?
2. ¿Qué valor tiene `"hola"[::-1][0]`?
3. ¿Qué imprime `bool("False")`?
4. ¿Qué diferencia hay entre `"3" * 3` y `3 * 3`?
5. ¿Qué devuelve `"a,b,,c".split(",")`?

Respuestas: 1) `3 1 -4`; 2) `'a'`; 3) `True`; 4) `'333'` frente a `9`; 5) `['a', 'b', '', 'c']`.
