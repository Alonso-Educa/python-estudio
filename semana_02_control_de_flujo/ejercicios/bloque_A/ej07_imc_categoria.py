# Retoma el IMC de la semana 1 y añade la categoría: bajo peso, normal, sobrepeso u obesidad.

# Calcula el índice de masa corporal (peso / altura²) con un decimal. Reto cuando llegues a la semana 2: añade la categoría.

peso = (float)(input("Introduce tu peso (kg): "))
altura = (float)(input("Introduce tu altura (cm): "))

# Bajo peso: menos de 18,5
# Peso normal: 18,5 – 24,9
# Sobrepeso: 25,0 – 29,9
# Obesidad: 30,0 o más

imc = peso / ((altura / 100)**2)

print(f"Tu índice de masa corporal es: {imc:.1f}")

if(imc>30):
    categoria = "Obesidad"
elif(imc>=25 and imc <=29.9):
    categoria = "Sobrepeso"
elif(imc>=18.5 and imc <=24.9):
    categoria = "Peso normal"
else:
    categoria = "Bajo peso"

print(f"La categoría de tu imc es: {categoria}")
