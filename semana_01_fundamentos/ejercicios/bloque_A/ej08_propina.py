# Pide el importe, el porcentaje de propina y el número de personas. Muestra cuánto paga cada una.

importe = (float)(input("Introduce el importe a pagar: "))
porcentaje = (float)(input("Introduce el porcentaje de propina: "))
personas = (int)(input("Introduce el número de personas: "))

propina = importe * porcentaje / 100
total = importe + propina
persona = total / personas

print(f"Importe: {importe:.2f}, propina ({porcentaje/100:.2%}): {propina:.2f}")
print(f"Total a pagar: {total:.2f}")
print(f"Pago por persona: {persona:.2f}")
