# Limpia `"   hOLA   mUNDO   "` y devuelve `Hola Mundo` (strip, title, replace/split y join).

cadena = "   hOLA   mUNDO   "

palabras = cadena.title().split()
nueva = " ".join(palabras)

print(f"Cadena original: {cadena}")
print(f"Cadena normalizada: {nueva}")
