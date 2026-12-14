# Pide dos números y un operador (`+ - * /`) y calcula con `match`. Controla la división entre cero.
a = (float)(input("Introduce el primer número: "))
b = (float)(input("Introduce el primer número: "))
operacion = input("Introduce la operación a realizar (+ - * / ^): ")

match operacion:
    case "+":
        print(f"{a}+{b} = {a+b}")
    case "-":
        print(f"{a}-{b} = {a-b}")
    case "*":
        print(f"{a}*{b} = {a*b}")
    case "/":
        print(f"{a}/{b} = {a/b}")
    case "^":
        print(f"{a}^{b} = {a**b}")
    case _:
        print(f"Operación no válida")
