import math

# Pide el radio y muestra el área y el perímetro con `math.pi`, a dos decimales.

radio = (float)(input("Introduce el radio de un círculo: "))

print(f"Perímetro: {2*math.pi*radio:.2f}")
print(f"Área: {math.pi*radio**2:.2f}")
