# Pide un precio sin IVA y muestra base, IVA (21 %) y total en tres líneas alineadas a la derecha.

base = (float)(input("Introduce el precio del producto: "))
iva = (int)(input("Introduce el porcentaje de iva: ")) / 100

total = base + base * iva

# Alineado 10 espacios a la derecha (> derecha, < izquierda y ^ total)
print(f"Base:  {base:>10.2f}")
print(f"IVA:   {iva:>10.0%}")
print(f"Total: {total:>10.2f}")
print(f"Total: {total:<10.2f}")
print(f"Total: {total:^10.2f}")
