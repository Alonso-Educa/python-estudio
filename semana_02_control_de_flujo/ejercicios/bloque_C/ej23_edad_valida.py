# Pide una edad hasta que sea un entero entre 0 y 120 (usa `isdigit` o `try/except`).

while True:
    edad = input("Introduce tu edad (0 - 120): ")

    if edad.isnumeric():
        edad = (int)(edad)
        if 0 <= edad <= 120:
            print(f"Tu edad es: {edad}")
            print("Eres mayor de edad") if edad >= 18 else print("Eres menor de edad")
            break
        else:
            print("Edad no válida (0 - 120)")
    else:
        print("Introduce un número")
