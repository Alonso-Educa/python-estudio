# Dibuja una pirámide centrada de altura `n` (con espacios a la izquierda).

n = (int)(
    input("Introduce un numero entero para imprimir una pirámide de caracteres: ")
)

for i in range(0, n):
    esp = " " * (n - 1 - i)
    car = "*" * ((i + 1) * 2 - 1)
    print(esp, car)
