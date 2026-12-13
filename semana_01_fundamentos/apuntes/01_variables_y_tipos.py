"""Semana 1 · Apuntes 1: variables, tipos y operadores.

Cómo usar este archivo: ejecútalo entero una vez y observa la salida. Después
copia fragmentos a un archivo tuyo, cambia los valores y comprueba qué pasa.
"""
import math

# ------------------------------------------------------------- variables
# Una variable es un nombre que apunta a un valor. No se declara el tipo.
nombre = "Ana"
edad = 30
altura = 1.68
es_estudiante = True
sin_valor = None

print(nombre, edad, altura, es_estudiante, sin_valor)

# type() dice de qué tipo es un valor
for valor in (nombre, edad, altura, es_estudiante, sin_valor):
    print(f"{valor!r:>8}  ->  {type(valor).__name__}")

# Asignación múltiple e intercambio
a, b = 1, 2
a, b = b, a
print("a =", a, "b =", b)

# ------------------------------------------------------------- aritmética
print("--- aritmética")
print(7 + 2, 7 - 2, 7 * 2)
print(7 / 2)      # 3.5   división real (siempre devuelve float)
print(7 // 2)     # 3     división entera
print(7 % 2)      # 1     resto
print(2 ** 10)    # 1024  potencia
print(divmod(17, 5))                      # (3, 2): cociente y resto
print(abs(-4), round(3.14159, 2), round(2.5), round(3.5))  # round(2.5) es 2

x = 10
x += 5      # equivale a x = x + 5
x *= 2
print("x =", x)

# ------------------------------------------------------------- comparaciones
print("--- comparaciones y lógicos")
n = 7
print(n > 5, n == 7, n != 7, 0 <= n < 10)
print(n > 5 and n % 2 == 0, n > 5 or n < 0, not n > 5)

print("--- decimales: cuidado")
print(0.1 + 0.2)                      # 0.30000000000000004
print(math.isclose(0.1 + 0.2, 0.3))   # forma correcta de comparar floats

print("--- valores verdaderos y falsos")
for v in (0, 1, "", "a", [], [0], None):
    print(f"{v!r:>5} -> {bool(v)}")

# ------------------------------------------------------------- conversiones
print("--- conversiones")
print(int("42") + 1, float("3.5") * 2, str(99) + "!", int(3.9), int(-3.9))
print(bool("False"))   # True: una cadena no vacía siempre es verdadera

# ------------------------------------------------------------- math
print("--- el módulo math")
print(math.sqrt(16), math.pi, math.floor(2.7), math.ceil(2.1), math.hypot(3, 4))

print("--- enteros grandes y separadores")
print(2 ** 100)
print(1_000_000 + 1)

# Es lo mismo
print(1_000000 + 1)
print(1000_000 + 1)
print(1000000 + 1)

# ------------------------------------------------------------- entrada
# input() siempre devuelve texto. Quita el # para probar:
# nombre = input("Nombre: ")
# edad = int(input("Edad: "))
# print(f"{nombre} tendrá {edad + 1} el año que viene")
