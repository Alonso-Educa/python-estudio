# Dado un entero de cuatro dígitos, calcula la suma de sus dígitos usando solo `//` y `%` (sin convertirlo a texto).

entero = (int)(input("Introduce un número entero de 4 dígitos: "))

if entero < 1000 or entero > 9999:
    print("El número introducido no tiene 4 dígitos")
else:
    d1 = entero // 1000
    d2 = (entero - d1 * 1000) // 100
    d3 = (entero - d1 * 1000 - d2 * 100) // 10
    d4 = entero - d1 * 1000 - d2 * 100 - d3 * 10

    print(f"Número entero: {entero}")
    print(f"Dígito 1: {d1}")
    print(f"Dígito 2: {d2}")
    print(f"Dígito 3: {d3}")
    print(f"Dígito 4: {d4}")
