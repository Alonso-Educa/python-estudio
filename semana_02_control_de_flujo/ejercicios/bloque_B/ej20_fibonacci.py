# Muestra los `n` primeros términos de la sucesión de Fibonacci.


def fib(n):
    return fib(n - 1) + fib(n - 2) if n > 1 else n


# n = (int)(input("Introduce un número para obtener su valor de sucesión de Fibonacci: "))
# print(f"La sucesión de Fibonacci de {n} es: {fib(n)}")

for i in range(0, 21):
    print(f"La sucesión de Fibonacci de {i} es: {fib(i)}")
