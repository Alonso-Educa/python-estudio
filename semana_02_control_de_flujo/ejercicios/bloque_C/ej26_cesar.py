import math

# Cifra una frase con el cifrado César (desplazamiento 3) solo en letras minúsculas, usando `ord` y `chr`. Después, descífrala.

frase = input("Introduce una frase: ")
while True:
    desp = input("Introduce el desplazamiento: ")
    if desp.isnumeric():
        desp = (int)(desp)
        # no haría falta esto porque isnumeric() rechazaría números negativos y decimales
        desp = math.trunc(desp)
        break
    else:
        print("Introduce un desplazamiento válido")


cifrado = ""

for i in range(0, len(frase)):
    cifrado += chr(ord(frase[i]) + desp) if frase[i] != " " else " "

print(f"Frase original: {frase}")
print(f"Frase cifrada: {cifrado}")
