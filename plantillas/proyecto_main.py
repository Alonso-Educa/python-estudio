"""Nombre del proyecto

Descripción breve: qué hace este programa.
"""


def mostrar_menu():
    print("\n=== MENÚ ===")
    print("1. Opción uno")
    print("2. Opción dos")
    print("0. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            pass
        elif opcion == "2":
            pass
        elif opcion == "0":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()
