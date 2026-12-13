# Con tres productos (nombre, cantidad, precio) muestra un ticket con columnas alineadas y total, usando f-strings con `:<15` y `:>8.2f`.

productos = []
for i in range(0, 3):
    nombre = input(f"\nIntroduce el nombre del producto {i}: ")
    cantidad = (int)(input(f"Introduce la cantidad del producto {i}: "))
    precio = (float)(input(f"Introduce el precio del producto {i}: "))

    productos.append(
        {
            "nombre": nombre,
            "cantidad": cantidad,
            "precio": precio,
        }
    )


for i in range(len(productos)):
    print(
        f"Producto {i}: {productos[i]["nombre"]} ({productos[i]["cantidad"]}) - {productos[i]["precio"]:.2f}"
    )
