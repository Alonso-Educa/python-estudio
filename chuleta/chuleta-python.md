# Chuleta de Python: de cero a avanzado

Repaso de Python 3 para Alonso · Diciembre 2026

## 1. Primeros pasos

Un programa es un archivo `.py` que se ejecuta de arriba abajo. Los bloques se marcan con **sangría** (4 espacios), no con llaves, y no hace falta `;`.

```python
# Esto es un comentario
nombre = input("¿Cómo te llamas? ")   # input siempre devuelve texto
edad = int(input("¿Edad? "))          # conversión a entero
print(f"Hola {nombre}, tienes {edad} años")
print("a", "b", sep="-", end="!\n")    # a-b!
```

Ayuda integrada: `help(str)`, `dir(lista)`, `type(x)`.

## 2. Variables, tipos y operadores

| Tipo | Ejemplo | Nota |
| --- | --- | --- |
| `int` | `42`, `1_000_000` | Sin límite de tamaño |
| `float` | `3.14`, `2e3` | Decimales aproximados |
| `bool` | `True`, `False` | Con mayúscula |
| `str` | `"hola"` | Inmutable |
| `None` | `None` | Ausencia de valor |

```python
7 / 2     # 3.5  división real
7 // 2    # 3    división entera
7 % 2     # 1    resto
2 ** 10   # 1024 potencia
x += 1    # no existe x++

== != < <= > >=        # comparación
and  or  not           # lógicos
in, not in             # pertenencia
is, is not             # identidad (úsalo con None)
0 <= x < 10            # comparaciones encadenadas
```

**Valores falsos:** `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `()`, `set()`. Todo lo demás es verdadero.

Conversiones: `int()`, `float()`, `str()`, `bool()`, `list()`.

## 3. Cadenas de texto

```python
s = "Python"
s[0]       # 'P'
s[-1]      # 'n'
s[0:3]     # 'Pyt'  (el final no se incluye)
s[::-1]    # 'nohtyP'
len(s)     # 6

s.upper(); s.lower(); s.strip()
s.replace("P", "J")        # devuelve una cadena nueva
s.startswith("Py"); s.find("th")   # True; 2 (-1 si no está)
"a,b,c".split(",")          # ['a', 'b', 'c']
"-".join(["a", "b"])        # 'a-b'
s.isdigit()                 # ¿son todo dígitos?

precio = 3.5
f"{precio:.2f} €"           # '3.50 €'
f"{42:05d}"                 # '00042'
f"{precio=}"                # 'precio=3.5' (para depurar)
```

## 4. Control de flujo

```python
if nota >= 9:
    print("Sobresaliente")
elif nota >= 5:
    print("Aprobado")
else:
    print("Suspenso")

estado = "par" if n % 2 == 0 else "impar"   # ternario

for i in range(5):          # 0 1 2 3 4
    ...
for i in range(2, 11, 2):   # 2 4 6 8 10
    ...
for i, fruta in enumerate(frutas, start=1):
    ...
for nombre, nota in zip(nombres, notas):
    ...

while intentos > 0:
    intentos -= 1
    if acertado:
        break       # sale del bucle
    continue        # salta a la siguiente vuelta
```

`match` (Python 3.10 o superior):

```python
match comando.split():
    case ["salir"]:
        print("Adiós")
    case ["sumar", a, b]:
        print(int(a) + int(b))
    case _:
        print("No entiendo")
```

## 5. Colecciones

| Estructura | Sintaxis | Ordenada | Mutable | Repetidos |
| --- | --- | --- | --- | --- |
| Lista | `[1, 2]` | Sí | Sí | Sí |
| Tupla | `(1, 2)` | Sí | No | Sí |
| Conjunto | `{1, 2}` | No | Sí | No |
| Diccionario | `{"a": 1}` | Por inserción | Sí | Claves no |

```python
# Listas
l = [3, 1, 2]
l.append(4); l.insert(0, 9); l.extend([5, 6])
l.remove(9)          # borra el primer 9
l.pop()              # quita y devuelve el último
l.sort()             # ordena la propia lista (devuelve None)
sorted(l, reverse=True)   # devuelve una copia
sum(l); min(l); max(l); len(l)

# Tuplas y desempaquetado
x, y = (10, 20)
a, b = b, a              # intercambio
primero, *resto = [1, 2, 3]

# Conjuntos
a | b   # unión
a & b   # intersección
a - b   # diferencia

# Diccionarios
d = {"ana": 7}
d["luis"] = 5
d.get("eva", 0)          # 0 si no existe, sin error
del d["luis"]
for clave, valor in d.items():
    ...
```

## 6. Comprensiones

```python
cuadrados = [x**2 for x in range(10)]
pares = [x for x in nums if x % 2 == 0]
longitudes = {p: len(p) for p in palabras}
iniciales = {p[0] for p in palabras}
total = sum(x**2 for x in range(1000))   # generador, no crea lista
```

## 7. Funciones

```python
def saludar(nombre, saludo="Hola"):
    """Documentación de la función."""
    return f"{saludo}, {nombre}"

saludar("Ana")
saludar(saludo="Buenas", nombre="Luis")

def sumar(*args, **kwargs):   # args: tupla, kwargs: diccionario
    return sum(args)

def dividir(a, b):
    return a // b, a % b      # devuelve una tupla

doble = lambda x: x * 2
sorted(alumnos, key=lambda al: al["nota"])
```

**Trampa clásica:** no uses una lista como valor por defecto, porque se comparte entre llamadas.

```python
def añadir(x, lista=None):
    if lista is None:
        lista = []
    lista.append(x)
    return lista
```

**Ámbito:** una variable creada dentro de una función es local. `global` y `nonlocal` permiten modificar las de fuera (úsalos poco).

## 8. Errores y excepciones

```python
try:
    n = int(input("Número: "))
    r = 10 / n
except ValueError:
    print("No es un número")
except ZeroDivisionError as e:
    print(e)
else:
    print(r)          # solo si no hubo error
finally:
    print("Fin")      # siempre

raise ValueError("La nota debe estar entre 0 y 10")

class SaldoInsuficiente(Exception):
    pass
```

Errores frecuentes: `SyntaxError`, `IndentationError`, `NameError`, `TypeError`, `ValueError`, `IndexError`, `KeyError`. Lee el mensaje **empezando por la última línea**.

## 9. Ficheros, CSV y JSON

```python
with open("datos.txt", "w", encoding="utf-8") as f:   # w sobrescribe, a añade
    f.write("hola\n")

with open("datos.txt", encoding="utf-8") as f:
    for linea in f:
        print(linea.strip())

import json, csv
from pathlib import Path

ruta = Path("datos") / "alumnos.json"
ruta.parent.mkdir(exist_ok=True)
ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
datos = json.loads(ruta.read_text(encoding="utf-8"))

with open("notas.csv", newline="", encoding="utf-8") as f:
    for fila in csv.DictReader(f):
        print(fila["nombre"])
```

## 10. Módulos y paquetes

```python
import math
from random import randint, choice
import datetime as dt
from utilidades import saludar   # archivo propio utilidades.py

if __name__ == "__main__":
    main()   # solo se ejecuta si lanzas este archivo directamente
```

| Módulo | Para qué |
| --- | --- |
| `math`, `statistics` | Cálculos |
| `random` | Azar |
| `datetime` | Fechas |
| `pathlib`, `os`, `shutil` | Archivos y carpetas |
| `collections` | `Counter`, `defaultdict`, `deque` |
| `itertools` | Combinaciones e iteración |
| `re` | Expresiones regulares |
| `sqlite3` | Base de datos local |

Paquetes externos: `pip install requests`. Cada proyecto debería tener su entorno virtual: `python -m venv .venv` y se activa en Windows con `.venv\Scripts\activate`. En Thonny se instalan desde *Herramientas → Gestionar paquetes*.

## 11. Programación orientada a objetos

```python
class Animal:
    especies = 0                      # atributo de clase

    def __init__(self, nombre):       # constructor
        self.nombre = nombre          # atributo de instancia
        self._energia = 100           # _ significa "uso interno"

    def hablar(self):
        raise NotImplementedError

    @property
    def energia(self):                # se lee como atributo
        return self._energia

    def __str__(self):
        return f"Animal: {self.nombre}"

class Perro(Animal):                  # herencia
    def __init__(self, nombre, raza):
        super().__init__(nombre)
        self.raza = raza

    def hablar(self):
        return "Guau"
```

Otros: `@classmethod` (recibe la clase, `cls`), `@staticmethod` (no recibe nada), métodos especiales `__repr__`, `__eq__`, `__len__`, `__lt__`.

`dataclass` evita escribir el constructor:

```python
from dataclasses import dataclass, field

@dataclass
class Alumno:
    nombre: str
    nota: float = 0.0
    telefonos: list[str] = field(default_factory=list)
```

## 12. Nivel avanzado

**Generadores:** producen valores de uno en uno y ahorran memoria.

```python
def cuenta_atras(n):
    while n > 0:
        yield n
        n -= 1

for x in cuenta_atras(3):
    print(x)
```

**Decoradores:** añaden comportamiento a una función sin tocar su código.

```python
import time
from functools import wraps

def cronometrar(func):
    @wraps(func)
    def envoltura(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        print(f"{func.__name__}: {time.perf_counter() - inicio:.3f} s")
        return resultado
    return envoltura

@cronometrar
def lenta():
    time.sleep(1)
```

**Gestores de contexto:** tus propios `with`.

```python
from contextlib import contextmanager

@contextmanager
def seccion(titulo):
    print("Inicio", titulo)
    try:
        yield
    finally:
        print("Fin", titulo)
```

**Anotaciones de tipo:** documentan y permiten revisar con herramientas como `mypy`; Python no las comprueba al ejecutar.

```python
def media(notas: list[float]) -> float | None:
    return sum(notas) / len(notas) if notas else None
```

**Asincronía:** útil para muchas esperas (red, disco), no para cálculo pesado.

```python
import asyncio

async def tarea(n):
    await asyncio.sleep(1)
    return n

async def main():
    print(await asyncio.gather(tarea(1), tarea(2)))   # tarda 1 s, no 2

asyncio.run(main())
```

## 13. Pruebas y buenas prácticas

```python
# test_calculos.py  (se ejecuta con: pytest)
from calculos import media

def test_media():
    assert media([4, 6]) == 5

def test_media_vacia():
    assert media([]) is None
```

- Nombres: `variables_y_funciones`, `Clases`, `CONSTANTES` (guía de estilo PEP 8).
- Funciones cortas que hagan una sola cosa.
- `is None` en lugar de `== None`.
- Copiar una lista: `b = a.copy()`. Con `b = a` las dos variables apuntan a la misma.
- Captura excepciones concretas, nunca un `except:` vacío.
