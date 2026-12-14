# Dado un entero positivo, aplica: si es par divide entre 2; si es impar multiplica por 3 y suma 1. Cuenta cuántos pasos hacen falta para llegar a 1.

n = input("Introduce un número: ")
a = 0

if n.isnumeric():
    n = (int)(n)
    if n > 1:
        while n != 1:
            if n % 2 == 0:
                n /= 2
            else:
                n = n * 3 + 1

            a += 1
        print(f"Número de acciones: {a}")
    else:
        print("Introduce un número positivo mayor a 1")

else:
    print("Introduce un número")
