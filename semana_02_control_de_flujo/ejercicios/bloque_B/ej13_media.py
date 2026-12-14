# Pide cuántos números se van a introducir, pídelos y muestra la media.

n = (int)(input("¿Cuántos números vas a introducir? "))

if n > 0:
    media = 0
    for i in range(n):
        numero = (float)(input(f"Introduce el numero {i+1}: "))
        media += numero / n

    print(f"La media de los numeros es de: {media}")
else:
    print("Introduce una cantidad real")
