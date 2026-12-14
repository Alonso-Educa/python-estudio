# Simula un cajero con saldo inicial. Menú: consultar, ingresar, retirar (sin pasar del saldo) y salir.

print("\n Bienvenido al cajero. ¿Qué desea hacer?")


def menu():
    print()
    print("=" * 40)
    print("menu".upper().center(40))
    print("=" * 40)
    print("1. Consultar saldo")
    print("2. Ingresar saldo")
    print("3. Retirar saldo")
    print("4. Salir")


saldo = 1000

while True:
    menu()
    opcion = input("Introduzca una opción: ")

    match opcion:
        case "1":
            print("Consultando saldo...")
            print(f"Su saldo es de: {saldo} €")
        case "2":
            ing = input("¿Cuánto dinero desea ingresar? ")
            if ing.isnumeric():
                ing = (float)(ing)
                saldo += ing
                print(f"Se ha añadido {ing} € a su cuenta. Saldo actual: {saldo}")
            else:
                print("Introduzca un saldo numérico")
        case "3":
            ret = input("¿Cuánto dinero desea retirar? ")
            if ret.isnumeric():
                ret = (float)(ret)
                if saldo >= ret:
                    saldo -= ret
                    print(f"Se ha retirado {ret} € de su cuenta. Saldo actual: {saldo}")
                else:
                    print(
                        "La cantidad a retirar no puede ser superior al saldo de la cuenta"
                    )
            else:
                print("Introduzca un saldo numérico")
        case "4":
            print("¡Hasta pronto!")
            break
        case _:
            print("Introduzca una opción válida")
