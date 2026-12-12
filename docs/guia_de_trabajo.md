# Guía de trabajo

## Cómo atacar un ejercicio

1. **Léelo dos veces** y reescríbelo con tus palabras en el docstring.
2. **Escribe un ejemplo concreto** de entrada y salida a mano. Si no sabes calcularlo tú, no puedes programarlo.
3. **Divide en pasos** en forma de comentarios (pseudocódigo) y convierte cada comentario en código.
4. **Avanza en pasos pequeños**: ejecuta tras cada cambio. Un error nuevo casi siempre está en las últimas tres líneas que has escrito.
5. **Pruébalo con entradas raras**: vacío, cero, negativos, un solo elemento, texto con tildes.
6. **Léelo al final** y pregúntate si se puede simplificar o si un nombre es confuso.

## Leer un error

Python muestra el error al final. Lee de abajo arriba:

1. La **última línea** dice el tipo de error y el motivo (`ValueError: invalid literal for int()`).
2. La línea de encima dice **en qué archivo y línea** ocurrió.
3. Si hay varias, la última de tu propio archivo suele ser la causa.

| Error | Suele significar |
| --- | --- |
| `SyntaxError` | Falta un `:`, un paréntesis o una comilla |
| `IndentationError` | Sangría mal alineada o mezcla de tabuladores y espacios |
| `NameError` | Nombre mal escrito o variable que aún no existe |
| `TypeError` | Operación entre tipos incompatibles (`"3" + 4`) |
| `ValueError` | Tipo correcto, valor inválido (`int("hola")`) |
| `IndexError` | Posición fuera de la lista |
| `KeyError` | Clave que no existe en el diccionario |
| `AttributeError` | Método o atributo que ese objeto no tiene |
| `ZeroDivisionError` | División entre cero |
| `ModuleNotFoundError` | Librería no instalada o nombre de archivo propio que choca con un módulo |

## Depurar en VS Code sin imprimir a ciegas

1. Haz clic a la izquierda del número de una línea: aparece un **punto rojo** (punto de interrupción).
2. Pulsa `F5` y elige «Depurador de Python → Archivo actual».
3. El programa se detiene en esa línea. En el panel izquierdo ves el valor de todas las variables.
4. `F10` ejecuta la línea siguiente, `F11` entra en una función, `F5` continúa.

Es la herramienta que más acelera el aprendizaje: te enseña qué ocurre realmente línea a línea.

## Cómo pedir ayuda bien

Incluye siempre:

- Qué querías conseguir.
- Tu código completo (o el fragmento mínimo que falla).
- El mensaje de error completo o la salida que no esperabas.
- Qué has probado ya.

## Convenciones de nombres

- Variables y funciones: `minusculas_con_guion_bajo`.
- Clases: `PrimeraMayuscula`.
- Constantes: `MAYUSCULAS`.
- Archivos: minúsculas, sin espacios ni tildes, y que **no** coincidan con módulos de Python (`random.py`, `json.py`, `csv.py`, `math.py`).
