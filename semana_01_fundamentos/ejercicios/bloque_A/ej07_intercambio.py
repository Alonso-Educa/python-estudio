# Pide dos valores e intercámbialos sin usar una variable auxiliar.

a = input("Introduce el primer valor: ")
b = input("Introduce el primer valor: ")

print(f"Valor a: {a}, valor b: {b}")

a, b = b, a
print(f"Valor a: {a}, valor b: {b}")
