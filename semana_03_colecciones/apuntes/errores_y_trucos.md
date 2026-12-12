# Errores típicos y trucos · Semana 3

## Errores que vas a ver

| Problema | Causa | Arreglo |
| --- | --- | --- |
| `b = a` y al cambiar `b` también cambia `a` | Es la misma lista, no una copia | `b = a.copy()` o `list(a)`; para listas anidadas, `copy.deepcopy` |
| `IndexError: list index out of range` | Índice mayor que `len - 1` | Comprueba `len(lista)` o recorre sin índices |
| `KeyError: 'clave'` | La clave no existe | `d.get("clave", valor)` o `if "clave" in d` |
| `lista.sort()` devuelve `None` | `sort` modifica la lista, no devuelve nada | `sorted(lista)` o `lista.sort()` sin asignar |
| `{}` no es un conjunto vacío | Es un diccionario vacío | `set()` |
| `tupla[0] = 5` da `TypeError` | Las tuplas son inmutables | Crea otra tupla o usa lista |
| `(5)` no es una tupla | Son paréntesis normales | `(5,)` |
| Matriz con `[[0] * 3] * 3` | Las tres filas son la misma lista | `[[0] * 3 for _ in range(3)]` |
| Quitar elementos mientras recorres | Saltos de elementos | Recorre una copia o usa comprensión |
| Claves que son listas | `TypeError: unhashable type` | Usa tuplas como clave |

## Trucos

- `sorted(datos, key=lambda x: x[1])` ordena por el segundo elemento. Añade `reverse=True` para el orden contrario.
- `sorted(d.items(), key=lambda kv: kv[1], reverse=True)` ordena un diccionario por valores.
- `max(d, key=d.get)` devuelve la clave con el mayor valor.
- `a, b = b, a` intercambia sin variable temporal.
- `x in conjunto` es mucho más rápido que `x in lista` si hay muchos elementos.
- `dict.setdefault(clave, []).append(x)` agrupa sin comprobar si existe la clave.
- `list(set(lista))` quita duplicados pero **pierde el orden**; usa `list(dict.fromkeys(lista))` para conservarlo.
- Una comprensión muy larga se lee peor que un bucle. Si ocupa más de dos líneas, ábrela en un `for`.

## Autotest

1. ¿Qué imprime `a = [1, 2, 3]; b = a; b.append(4); print(a)`?
2. ¿Cómo obtienes `[2, 4, 6]` con una comprensión a partir de `range(1, 7)`?
3. ¿Qué devuelve `{1, 2, 3} & {2, 3, 4}`?
4. ¿Qué devuelve `{"a": 1}.get("b")`?
5. ¿Qué imprime `print(list("hola")[::-1])`?

Respuestas: 1) `[1, 2, 3, 4]`; 2) `[x for x in range(1, 7) if x % 2 == 0]`; 3) `{2, 3}`; 4) `None`; 5) `['a', 'l', 'o', 'h']`.
