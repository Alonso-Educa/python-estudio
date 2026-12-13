# Pide una frase y muestra su longitud, en mayúsculas, en minúsculas, al revés, la primera y la última letra.

frase = input("Introduce una frase: ")

print(f"Frase original: {frase}")
print(f"Longitud de la frase: {len(frase)}")
print(f"Frase en mayúsculas: {frase.upper()}")
print(f"Frase en minúsculas: {frase.lower()}")
print(
    f"Frase al revés: {frase[::-1]}"
)  ## poner [::-1] hace que se invierta el string, no funciona con emojis
print(f"Primera letra de la frase: {frase[0]}")
print(f"Última letra de la frase: {frase[len(frase)-1]}")
