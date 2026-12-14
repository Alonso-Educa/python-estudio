# Del 1 al 100: «Fizz» si es múltiplo de 3, «Buzz» si lo es de 5, «FizzBuzz» si lo es de ambos, y el número en otro caso.

for i in range(0, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(f"FizzBuzz")
    elif i % 3 == 0:
        print(f"Fizz")
    elif i % 5 == 0:
        print(f"Buzz")
    else:
        print(f"{i}")
