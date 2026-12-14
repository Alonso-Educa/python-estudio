# Muestra los números primos hasta 100.


def es_primo(n):
    for i in range(2, n):
        if n % i == 0:
            return False

    return True


for i in range(0, 101):
    if es_primo(i):
        print(i)
