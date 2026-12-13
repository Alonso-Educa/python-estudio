# Dado capital, interés anual (%) y años, calcula el capital final con interés compuesto.

capital = (float)(input("Introduce tu capital: "))
interes = (float)(input("Introduce el interés aplicado: "))
tiempo = (float)(input("Introduce cuántos años lo has dejado: "))

# Fórmula: C₀ × (1 + i) ^ t

cf = capital * (1 + interes/100) ** tiempo

print(f"El capital final con interés compuesto es: {cf:.2f}")
