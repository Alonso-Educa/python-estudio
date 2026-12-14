import re

# Pide una contraseña hasta que tenga al menos 8 caracteres, una mayúscula, una minúscula y un dígito. Indica qué le falta.

while True:
    pswd = input(
        "Introduce una contraseña que tenga al menos 8 caracteres, una mayúscula, una minúscula, un dígito y un símbolo: "
    )
    correcto = True

    if re.search(r".{8,}", pswd) is None:
        print("La contraseña debe contener al menos 8 caracteres")
        correcto = False
    if re.search(r"[A-ZÁÉÍÓÚÑ]+", pswd) is None:
        print("La contraseña debe contener al menos una mayúscula")
        correcto = False
    if re.search(r"[a-záéíóúñ]", pswd) is None:
        print("La contraseña debe contener al menos una minuscula")
        correcto = False
    if re.search(r"[0-9]+", pswd) is None:
        print("La contraseña debe contener al menos un dígito")
        correcto = False
    if re.search(r"[_\-/*^<>:;,.]+", pswd) is None:
        print("La contraseña debe contener al menos un símbolo")
        correcto = False

    if correcto:
        print("Tu contraseña cumple con el patrón pedido")
        break

    continue
