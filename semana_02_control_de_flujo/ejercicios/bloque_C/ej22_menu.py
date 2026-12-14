# Haz un menú que se repita hasta elegir «Salir». Debe tener tres opciones que muestren mensajes distintos y avisar si la opción no es válida.


def menu():
    print()
    print("=" * 40)
    print("menu".upper().center(40))
    print("=" * 40)
    print("1. Mensaje 1: Imprimir 'hola'")
    print("2. Mensaje 2: Imprimir 'adiós'")
    print("3. Mensaje 3: Imprimir 'pepe'")
    print("4. Salir")


while True:
    menu()
    entrada = input("Introduce un valor: ")

    match entrada:
        case "1":
            print("Hola")
        case "2":
            print("Adiós")
        case "3":
            print("Pepe")
        case "4":
            print("Saliendo...")
            break
        case _:
            print("Opción no válida")

    continue
