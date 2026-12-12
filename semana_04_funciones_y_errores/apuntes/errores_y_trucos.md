# Errores típicos y trucos · Semana 4

## Errores que vas a ver

| Problema | Causa | Arreglo |
| --- | --- | --- |
| La función imprime pero al usar su resultado sale `None` | Usaste `print` en vez de `return` | Devuelve el valor con `return` |
| `def f(x, lista=[])` acumula datos entre llamadas | El valor por defecto mutable se crea una sola vez | `lista=None` y dentro `if lista is None: lista = []` |
| `UnboundLocalError` | Asignas a una variable global dentro de la función sin declararla | Pasa el valor como parámetro y devuélvelo |
| `RecursionError` | Falta el caso base o no se acerca a él | Revisa la condición de parada |
| `TypeError: f() takes 2 positional arguments but 3 were given` | Argumentos de más | Revisa la firma o usa `*args` |
| `except:` sin tipo captura todo, incluso errores de programación | Demasiado genérico | Captura `ValueError`, `KeyError`... |
| `return` dentro de un bucle con la intención de acumular | Termina la función en la primera vuelta | Acumula en una variable y devuelve al final |
| Función que modifica la lista que recibe sin que lo esperes | Las listas se pasan por referencia | Trabaja con una copia y avisa en el docstring |

## Trucos

- Una función **pura** (mismos argumentos → mismo resultado, sin efectos) es la más fácil de comprobar. Intenta que la lógica sea pura y que `input`/`print` vivan en otras funciones.
- Nombre claro de función = verbo + objeto: `calcular_media`, `validar_dni`, `pedir_entero`.
- Si pasas de 20 líneas, probablemente la función hace demasiado.
- Ante un error, lee el **traceback de abajo arriba** (consulta `docs/guia_de_trabajo.md`).
- Captura excepciones solo donde puedas **hacer algo útil**. Si no sabes qué hacer con el error, déjalo subir.
- `raise ValueError("mensaje claro")` mejor que devolver `-1` o `None` cuando el dato es inválido.
- Un `assert` documenta lo que debe cumplirse: `assert media([2, 4]) == 3`.
- Con `help(mi_funcion)` ves el docstring: ponlo siempre en las funciones públicas.

## Autotest

1. ¿Qué devuelve una función sin `return`?
2. ¿Qué imprime `def f(a, b=2, *args, **kw): print(a, b, args, kw)` al llamar `f(1, 3, 4, x=5)`?
3. ¿Qué ocurre si `except ValueError:` y dentro del `try` salta `KeyError`?
4. ¿Cuándo se ejecuta el bloque `else` de un `try`?
5. ¿Qué dos partes necesita una función recursiva?

Respuestas: 1) `None`; 2) `1 3 (4,) {'x': 5}`; 3) no lo captura y el programa falla; 4) si el `try` no lanzó ninguna excepción; 5) caso base y llamada recursiva que se acerca al caso base.
