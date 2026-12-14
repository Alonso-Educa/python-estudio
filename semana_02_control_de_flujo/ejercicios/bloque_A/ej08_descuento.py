# Una tienda aplica: menos de 50 € sin descuento, de 50 a 100 un 5 %, de 100 a 200 un 10 %, más de 200 un 20 %. Muestra el precio final.

print("Descuentos:")
print("0 - 50 € -> Nada")
print("50 - 100 € -> 5%")
print("100 - 200 € -> 10%")
print("x > 200 € -> 20%\n")

precio = (float)(input("Introduce el precio (€) de tu compra: "))

if precio >= 0:
    if precio < 50:
        descuento = 0
    elif precio < 100:
        descuento = 0.05
    elif precio < 200:
        descuento = 0.1
    else:
        descuento = 0.2

    print(
        f"El precio de la compra es de {precio:.2f} €. Se aplicará un descuento de {descuento:.0%}: {precio*descuento:.2f} €"
    )
    print(f"El nuevo precio de la compra es de: {precio - precio*descuento:.2f} €")
else:
    print("Introduce un precio válido")
