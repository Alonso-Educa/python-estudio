"""Semana 3 · Apuntes 1: listas, tuplas y conjuntos."""

# ------------------------------------------------------------- listas
numeros = [5, 3, 8, 1]
numeros.append(9)            # añade al final
numeros.insert(0, 7)         # añade en una posición
numeros.extend([2, 6])       # añade varios
print(numeros)

numeros.remove(8)            # quita el primer 8
ultimo = numeros.pop()       # quita y devuelve el último
print(ultimo, numeros)

print(numeros[0], numeros[-1], numeros[1:4], numeros[::-1])
print(len(numeros), sum(numeros), min(numeros), max(numeros))
print(3 in numeros, numeros.index(3), numeros.count(5))

# sort() modifica la lista y devuelve None; sorted() devuelve una nueva
copia_ordenada = sorted(numeros, reverse=True)
print(copia_ordenada, numeros)
numeros.sort()
print(numeros)

# Ordenar con criterio
palabras = ["pera", "uva", "manzana", "kiwi"]
print(sorted(palabras, key=len))
print(sorted(palabras, key=lambda p: p[-1]))

# Copias y referencias
a = [1, 2, 3]
b = a            # MISMA lista
c = a.copy()     # copia
b.append(4)
print("a:", a, "c:", c)

# Listas anidadas: ¡cuidado con la multiplicación!
mal = [[0] * 3] * 3
mal[0][0] = 1
print(mal)       # las tres filas cambian
bien = [[0] * 3 for _ in range(3)]
bien[0][0] = 1
print(bien)

# ------------------------------------------------------------- tuplas
punto = (3, 4)
x, y = punto
print(x, y)
primero, *resto = [10, 20, 30, 40]
print(primero, resto)
inicio, *medio, fin = "abcde"
print(inicio, medio, fin)
una = (5,)       # la coma crea la tupla
print(type(una), type((5)))

# Las tuplas sirven como claves de diccionario
distancias = {("Madrid", "Valencia"): 355, ("Madrid", "Sevilla"): 530}
print(distancias[("Madrid", "Sevilla")])

# ------------------------------------------------------------- conjuntos
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a | b, a & b, a - b, a ^ b)   # unión, intersección, diferencia, simétrica
print(a.issubset({1, 2, 3, 4, 5}), a.isdisjoint({9}))
a.add(10)
a.discard(99)      # no da error si no existe (remove sí)
print(a)

duplicados = [3, 1, 3, 2, 1]
print(list(set(duplicados)))                  # quita repetidos (sin orden garantizado)
print(list(dict.fromkeys(duplicados)))        # quita repetidos conservando el orden

vacio_conjunto = set()    # {} sería un diccionario
print(type(vacio_conjunto), type({}))
