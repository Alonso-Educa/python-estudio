import math

# Calcula el máximo común divisor con el algoritmo de Euclides usando `while`.


def mcd(n, m):
    n = (int)(math.fabs(n))
    m = (int)(math.fabs(m))
    mcd = 1

    for i in range(1, min(n, m)):
        if n % i == 0 and m % i == 0:
            mcd = i

    return mcd


print("Introduce dos números enteros para ver sus divisores")
n = input("Introduce el primer un número entero: ")
m = input("Introduce el segundo número entero: ")

if n.isnumeric() and m.isnumeric():
    n = (int)(n)
    m = (int)(m)

    print(f"El máximo común divisor (MCD) de {n} y {m} es: {mcd(n,m)}")
else:
    print("Introduce números válidos")
