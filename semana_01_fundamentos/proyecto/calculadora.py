def menu():
    print("\nOperaciones:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Potencia")
    print("6. Resto")
    print("7. Salir")


def operacion(accion):
    match accion:
        case "suma":
            a, b = numeros()
            print(f"a+b = {a + b}")

        case "resta":
            a, b = numeros()
            print(f"a-b = {a - b}")

        case "multiplicacion":
            a, b = numeros()
            print(f"a*b = {a * b}")

        case "division":
            a, b = numeros()
            if b == 0:
                print("Error: No se puede dividir entre cero")
            else:
                print(f"a/b = {a / b}")

        case "potencia":
            a, b = numeros()
            print(f"a^b = {a ** b}")

        case "resto":
            a, b = numeros()
            if b == 0:
                print("Error: No se puede calcular el resto entre cero")
            else:
                print(f"a%b = {a % b}")

        case _:
            print("Opción no válida")


def numeros():
    a = (int)(input("Introduce el primer numero: "))
    b = (int)(input("Introduce el segundo numero: "))
    return [a, b]


while True:
    menu()
    opcion = (int)(input("Introduce una opcion: "))
    match opcion:
        case 1:
            opcion = "suma"
        case 2:
            opcion = "resta"
        case 3:
            opcion = "multiplicacion"
        case 4:
            opcion = "division"
        case 5:
            opcion = "potencia"
        case 6:
            opcion = "resto"
        case 7:
            print("Adiós")
            break
        case _:
            opcion = "-"

    operacion(opcion)
