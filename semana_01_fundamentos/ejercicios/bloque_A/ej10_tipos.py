# Crea una variable de cada tipo y muestra su `type()`. Después prueba `"12" + 3` y anota en un comentario el error y por qué ocurre.

entero = 3
decimal = 3.14
string = "Hola"
booleano = True
nulo = None

for valor in (entero, decimal, string, booleano, nulo):
    print(f"{valor!r}  ->  {type(valor).__name__}")
