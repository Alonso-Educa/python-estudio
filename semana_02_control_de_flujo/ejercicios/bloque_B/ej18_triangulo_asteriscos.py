# Dibuja un triángulo de asteriscos de altura `n`.

n = (int)(
    input("Introduce un numero entero para imprimir un triángulo de caracteres: ")
)

for i in range(0, n):
    car = "*" * (i + 1)
    print(car)
