# Muestra un entero en binario, octal y hexadecimal con `bin`, `oct`, `hex` y con formato `:b`, `:o`, `:x`.

entero = (int)(input("Introduce un entero: "))

print(f"Número entero original: {entero}")

print(f"Binario: {bin(entero)}")
print(f"Binario: {entero:#08b}")

print(f"Octal: {oct(entero)}")
print(f"Octal: {entero:#o}")

print(f"Hexadecimal: {hex(entero)}")
print(f"Hexadecimal: {entero:#x}")
