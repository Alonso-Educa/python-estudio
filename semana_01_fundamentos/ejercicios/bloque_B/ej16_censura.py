# Pide una frase y una palabra. Sustituye la palabra por asteriscos de la misma longitud.

frase = input("Introduce una frase: ")

censura = ""
for i in range(len(frase)):
    censura += " " if frase[i] == " " else "*"  # ternario

print(f"Frase original:  {frase}")
print(f"Frase censurada: {censura}")
