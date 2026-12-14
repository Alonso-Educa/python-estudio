# Dado un importe en céntimos, desglósalo en billetes y monedas de euro con el menor número posible (`//` y `%`).

importe = round(float(input("Introduce un importe en euros: ")) * 100)

# hay que hacerlo usando int porque se pierde valor por culpa de los errores de punto flotante con el float
dinero = [50000, 20000, 10000, 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
cambio = []

for i in range(len(dinero)):
    cambio.append(0)
    while importe // dinero[i] >= 1:
        importe -= dinero[i]
        cambio[i] += 1

for i in range(len(dinero)):
    print(f"Se desglosa en {cambio[i]} billetes/monedas de {dinero[i]/ 100:.2f}")


# se puede hacer también usando divmod e imprimiendolo directamente
# for valor in dinero:
#     cantidad, importe = divmod(importe, valor)
#     print(f"Se desglosa en {cantidad} billetes/monedas de {valor / 100:.2f} €")
