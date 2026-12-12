# Errores típicos y trucos · Semana 6

## Errores que vas a ver

| Problema | Causa | Arreglo |
| --- | --- | --- |
| `TypeError: __init__() missing 1 required positional argument` | Faltan argumentos al crear el objeto | Revisa la firma de `__init__` |
| `NameError: name 'nombre' is not defined` dentro de un método | Olvidaste `self.` | Usa `self.nombre` |
| `AttributeError: ... has no attribute 'x'` | Atributo no creado o mal escrito | Defínelo en `__init__` |
| Todos los objetos comparten la misma lista | Atributo de clase mutable (`lista = []` fuera de `__init__`) | Créala dentro de `__init__`: `self.lista = []` |
| Método olvidado el `self` como primer parámetro | `TypeError: takes 0 positional arguments but 1 was given` | `def metodo(self, ...)` |
| `print(objeto)` muestra `<__main__.Clase object at 0x...>` | Sin `__str__` | Define `__str__` |
| `super().__init__()` olvidado en la hija | Atributos de la base sin crear | Llámalo al principio de `__init__` |
| Comparar con `==` objetos distintos da `False` | Sin `__eq__` | Impleméntalo, o usa `@dataclass` |
| Bucle infinito en una propiedad | El *setter* asigna a `self.nombre` en vez de `self._nombre` | Guarda en el atributo con guion bajo |

## Trucos

- Convención: `_atributo` significa «uso interno». Python no lo impide, pero avisa a quien lea tu código.
- Usa `@property` para atributos calculados (`area`) o con validación, y atributos normales para el resto. No escribas getters y setters para todo.
- Herencia = «es un» (un perro **es un** animal). Composición = «tiene un» (un coche **tiene un** motor). Ante la duda, prefiere composición.
- `isinstance(obj, Clase)` comprueba el tipo; `type(obj).__name__` muestra su nombre.
- Si una clase solo guarda datos, `@dataclass` te ahorra `__init__`, `__repr__` y `__eq__`.
- `__repr__` es para desarrolladores (sin ambigüedad); `__str__` para usuarios (legible).
- `vars(obj)` o `obj.__dict__` muestra los atributos: muy útil para depurar.
- Un método que no usa `self` probablemente debería ser `@staticmethod` o una función del módulo.

## Autotest

1. ¿Qué diferencia hay entre una clase y un objeto?
2. ¿Cuándo se ejecuta `__init__`?
3. ¿Qué diferencia hay entre `@classmethod` y `@staticmethod`?
4. ¿Qué hace `super()`?
5. ¿Para qué sirve `@dataclass`?

Respuestas: 1) la clase es el molde, el objeto una instancia concreta; 2) al crear el objeto, `Clase(...)`; 3) `classmethod` recibe la clase (`cls`) y `staticmethod` nada; 4) da acceso a los métodos de la clase padre; 5) genera automáticamente `__init__`, `__repr__` y `__eq__` a partir de los atributos declarados.
