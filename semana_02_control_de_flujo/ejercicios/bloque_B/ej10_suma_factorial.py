# Para un entero `n`, calcula la suma de 1 a n y el factorial de n.


def suma_n(n):
    return suma_n(n - 1) + n if n > 1 else n


def fact(n):
    return 1 if n == 0 or n == 1 else fact(n - 1) * n


n = (int)(input("Introduzca un número entero: "))

if n >= 0:
    print(f"Suma de 1 a {n}: {suma_n(n)}")
    print(f"Factorial de {n}: {fact(n)}")
else:
    print("Introduce un número mayor a 0")
