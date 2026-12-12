"""Semana 7 · Apuntes 1: generadores e iteradores."""
import sys
from itertools import accumulate, chain, combinations, count, cycle, groupby, islice, product


# ------------------------------------------------------------- generadores
def cuenta_atras(n):
    while n > 0:
        yield n               # pausa aquí y devuelve el valor
        n -= 1


print(list(cuenta_atras(5)))

g = cuenta_atras(3)
print(next(g), next(g), next(g))
try:
    next(g)
except StopIteration:
    print("generador agotado")

print(list(g))                # vacío: ya está agotado


# ------------------------------------------------------------- generador infinito
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


print(list(islice(fibonacci(), 12)))


# ------------------------------------------------------------- expresiones generadoras y memoria
lista = [n * n for n in range(100_000)]
generador = (n * n for n in range(100_000))
print(sys.getsizeof(lista), "bytes frente a", sys.getsizeof(generador), "bytes")
print(sum(n * n for n in range(1_000_000)))
print(any(n > 99_990 for n in range(100_000)), all(n >= 0 for n in range(10)))


# ------------------------------------------------------------- pipeline perezoso
def leer(lineas):
    for linea in lineas:
        print("  leyendo", repr(linea))
        yield linea


def limpiar(lineas):
    for linea in lineas:
        yield linea.strip().lower()


def solo_largas(lineas, minimo=4):
    for linea in lineas:
        if len(linea) >= minimo:
            yield linea


datos = ["  Hola ", "ok", " Mundo ", "yo"]
tuberia = solo_largas(limpiar(leer(datos)))
print("Aún no se ha leído nada")
for resultado in tuberia:
    print("recibido:", resultado)


# ------------------------------------------------------------- yield from
def aplanar(listas):
    for sublista in listas:
        yield from sublista


print(list(aplanar([[1, 2], [3], [4, 5]])))


# ------------------------------------------------------------- iterador con clase
class Rango:
    def __init__(self, inicio, fin, paso=1):
        self.inicio, self.fin, self.paso = inicio, fin, paso

    def __iter__(self):
        self._actual = self.inicio
        return self

    def __next__(self):
        if self._actual >= self.fin:
            raise StopIteration
        valor = self._actual
        self._actual += self.paso
        return valor


print(list(Rango(0, 10, 3)))


# ------------------------------------------------------------- itertools
print(list(chain([1, 2], "ab", (9,))))
print(list(islice(cycle("AB"), 5)))
print(list(islice(count(10, 5), 4)))
print(list(accumulate([1, 2, 3, 4])))
print(list(product("ab", [0, 1])))
print(list(combinations(range(4), 2)))

palabras = sorted(["pera", "uva", "kiwi", "sol", "luna"], key=len)
for longitud, grupo in groupby(palabras, key=len):
    print(longitud, list(grupo))
