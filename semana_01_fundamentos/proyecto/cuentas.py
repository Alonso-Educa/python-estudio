# 1. Pide el nombre del local, el importe total de la cuenta, el porcentaje de propina y el número de n_comensales.
# 2. Calcula la propina, el total con propina y lo que paga cada comensal.
# 3. Muestra un ticket con este formato (los números deben estar alineados a la derecha y con dos decimales):

# ```
# ==============================
#          LA TABERNA
# ==============================
# Cuenta:            84.50 €
# Propina (10%):      8.45 €
# Total:             92.95 €
# Comensales:             4
# ------------------------------
# Cada uno paga:     23.24 €
# ==============================

# 1. pedir datos de la cuenta
local = input("Introduce el nombre del local: ")
importe = (float)(input("Introduce el importe total (€) de la cuenta: "))
porcentaje_iva = (float)(input("Introduce el porcentaje de iva: ")) / 100
porcentaje_propina = (float)(input("Introduce el porcentaje de propina: ")) / 100
n_comensales = (int)(input("Introduce el número de comensales: "))

comensales = []
for i in range(n_comensales):
    nombre = input(f"Introduce el nombre del comensal {i+1}: ")
    comensales.append(nombre.title())
comensales.sort()

# 2. calcular datos
iva = importe * porcentaje_iva
propina = importe * porcentaje_propina
total = importe + iva + propina
comensal = total / n_comensales


# 3. mostrar ticket con el formato pedido
separador1 = "=" * 50
separador2 = "-" * 50

print(f"\n{separador1}")
print(f"{local.upper().center(50)}")
print(separador1)

print(f"Cuenta:          {importe:>33.2f}")
print(f"IVA ({porcentaje_iva:.2%}):    {iva:>33.2f}")
print(f"Propina ({porcentaje_propina:.2%}): {propina:>32.2f}")
print(f"Total:           {total:>33.2f}")
print(f"Comensales:      {n_comensales:>33}")

print(separador2)
print(f"Cada uno paga:   {comensal:>33.2f}")
print(f"¡Gracias! {", ".join(comensales).center(37)} :)")
print(separador1)


# extra: cambio de divisa
divisas = {
    "USD ($)": 1.08,
    "MXN ($)": 21.24,
    "Yuanes (CNY)": 7.2,
    "Yenes (¥)": 173.72,
}
print("\nDesea cambiar la divisa del precio?")
for divisa in divisas.keys():
    print(f"Cambiar a {divisa}? -> {divisa.split(" ")[0].lower()}")
divisa = input("Introduzca la divisa a la que quiera cambiar: ").lower()
match divisa:
    case "usd":
        print(f"El total ({total:.2f} €) en USD es de: {total*divisas['USD ($)']:.2f} $")
    case "mxn":
        print(f"El total ({total:.2f} €) en pesos mexicanos es de: {total*divisas['MXN ($)']:.2f} $")
    case "yuanes":
        print(f"El total ({total:.2f} €) en USD es de: {total*divisas['Yuanes (CNY)']:.2f} CNY")
    case "yenes":
        print(f"El total ({total:.2f} €) en Yenes es de: {total*divisas['Yenes (¥)']:.2f} ¥")
    case _:
        print(f"No has introducido ninguna divisa a cambiar")


# extra: división del precio
print("\nDivisión del precio en billetes/monedas: ")
dinero = [50000, 20000, 10000, 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
cambio = []
importe = (round)(total * 100)
for valor in dinero:
    cantidad, importe = divmod(importe, valor)
    print(f"Se desglosa en {cantidad} billetes/monedas de {valor / 100:.2f} €")
