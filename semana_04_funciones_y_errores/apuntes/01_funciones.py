"""Semana 4 · Apuntes 1: funciones."""
import time


# ------------------------------------------------------------- definir y llamar
def saludar(nombre, saludo="Hola"):
    """Devuelve un saludo.

    Args:
        nombre: a quién saludar.
        saludo: palabra de saludo (por defecto "Hola").
    """
    return f"{saludo}, {nombre}"


print(saludar("Ana"))
print(saludar("Luis", "Buenas"))
print(saludar(saludo="Eh", nombre="Eva"))   # argumentos con nombre


# ------------------------------------------------------------- return vs print
def suma_mal(a, b):
    print(a + b)        # solo muestra, no devuelve nada


def suma_bien(a, b):
    return a + b


print(suma_mal(2, 3))   # imprime 5 y luego None
print(suma_bien(2, 3) * 10)


# ------------------------------------------------------------- varios retornos
def estadisticas(lista):
    return min(lista), max(lista), sum(lista) / len(lista)


minimo, maximo, media = estadisticas([4, 8, 6])
print(minimo, maximo, media)


# ------------------------------------------------------------- *args y **kwargs
def sumar(*numeros):
    """Recibe cualquier número de argumentos posicionales (tupla)."""
    return sum(numeros)


def mostrar(**datos):
    """Recibe argumentos con nombre (diccionario)."""
    for clave, valor in datos.items():
        print(f"  {clave} = {valor}")


print(sumar(1, 2, 3, 4))
mostrar(nombre="Ana", edad=30)

valores = [1, 2, 3]
print(sumar(*valores))            # desempaqueta una lista como argumentos
opciones = {"saludo": "Hey", "nombre": "Eva"}
print(saludar(**opciones))        # desempaqueta un diccionario


# ------------------------------------------------------------- valor por defecto mutable
def mal(x, lista=[]):
    lista.append(x)
    return lista


def bien(x, lista=None):
    if lista is None:
        lista = []
    lista.append(x)
    return lista


print(mal(1), mal(2))     # [1] y luego [1, 2]: se comparte la lista
print(bien(1), bien(2))   # [1] y [2]

# ------------------------------------------------------------- ámbito
contador = 0


def incrementar_mal():
    contador = 99       # crea una variable LOCAL; no toca la global
    return contador


def incrementar_global():
    global contador     # evítalo siempre que puedas
    contador += 1


incrementar_mal()
incrementar_global()
print("contador =", contador)


# ------------------------------------------------------------- funciones como valores
def aplicar(lista, funcion):
    return [funcion(x) for x in lista]


print(aplicar([1, 2, 3], lambda x: x * 10))
print(aplicar(["a", "b"], str.upper))

alumnos = [("Ana", 7), ("Luis", 9), ("Eva", 7)]
print(sorted(alumnos, key=lambda a: (-a[1], a[0])))   # nota desc, nombre asc


def multiplicador(n):
    """Devuelve una función (closure) que recuerda n."""
    def multiplicar(x):
        return x * n
    return multiplicar


triple = multiplicador(3)
print(triple(5))


# ------------------------------------------------------------- recursividad
def factorial(n):
    if n <= 1:               # caso base
        return 1
    return n * factorial(n - 1)   # llamada que se acerca al caso base


print(factorial(5))

memo = {}


def fibonacci(n):
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fibonacci(n - 1) + fibonacci(n - 2)
    return memo[n]


inicio = time.perf_counter()
print(fibonacci(80), f"({time.perf_counter() - inicio:.5f} s)")
