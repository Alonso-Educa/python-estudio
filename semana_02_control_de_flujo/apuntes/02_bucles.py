"""Semana 2 · Apuntes 2: bucles.

Ejecuta el archivo y observa. Después intenta predecir la salida de cada
bloque ANTES de ejecutarlo.
"""

# ------------------------------------------------------------- range
print(list(range(5)))          # [0, 1, 2, 3, 4]
print(list(range(2, 8)))       # [2, 3, 4, 5, 6, 7]
print(list(range(10, 0, -3)))  # [10, 7, 4, 1]

# ------------------------------------------------------------- for
for i in range(3):
    print("vuelta", i)

for letra in "Hola":
    print(letra, end=" ")
print()

frutas = ["manzana", "pera", "uva"]
for i, fruta in enumerate(frutas, start=1):
    print(i, fruta)

nombres = ["Ana", "Luis", "Eva"]
notas = [7, 5, 9]
for nombre, nota in zip(nombres, notas):
    print(f"{nombre}: {nota}")

# ------------------------------------------------------------- acumuladores
total = 0                 # suma: empieza en 0
producto = 1              # producto: empieza en 1
for n in range(1, 6):
    total += n
    producto *= n
print("suma =", total, "producto =", producto)

mayor = None
for n in [3, 9, 2, 7]:
    if mayor is None or n > mayor:
        mayor = n
print("mayor =", mayor)

# ------------------------------------------------------------- while
n = 5
while n > 0:
    print(n, end=" ")
    n -= 1
print("¡despegue!")

# ------------------------------------------------------------- break y continue
for n in range(1, 11):
    if n % 2 == 0:
        continue          # salta a la siguiente vuelta
    if n > 7:
        break             # sale del bucle
    print("impar:", n)

# Patrón de validación: while True + break
respuestas = iter(["abc", "-4", "12"])   # simula lo que escribiría el usuario
while True:
    texto = next(respuestas)
    print("Usuario escribe:", texto)
    if texto.isdigit():
        valor = int(texto)
        break
    print("No válido")
print("Valor aceptado:", valor)

# ------------------------------------------------------------- for ... else
for candidato in (15, 17):
    for d in range(2, candidato):
        if candidato % d == 0:
            print(candidato, "no es primo")
            break
    else:
        # Solo se ejecuta si el bucle NO terminó por break
        print(candidato, "es primo")

# ------------------------------------------------------------- bucles anidados
for fila in range(1, 4):
    for columna in range(1, 4):
        print(f"{fila * columna:>3}", end="")
    print()

# Triángulo
for fila in range(1, 5):
    print("*" * fila)

# Pirámide
altura = 4
for fila in range(1, altura + 1):
    print(" " * (altura - fila) + "*" * (2 * fila - 1))
