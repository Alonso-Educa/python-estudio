# Muestra la tabla de multiplicar de un número, del 1 al 10, con el formato `7 x 3 = 21`.

n = (float)(input("Introduzca un número: "))

for i in range(1,11):
    print(f"{n} * {i} = {n*i}")
