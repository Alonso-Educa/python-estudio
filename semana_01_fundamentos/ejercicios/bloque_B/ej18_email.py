# Dado `nombre.apellido@dominio.es`, extrae el usuario y el dominio con `split` o `find`.

email = input("Introduce tu email: ")

usuario, dominio = email.split("@")
dominio = dominio.split(".")[0]

print(f"Usuario: {usuario}")
print(f"Dominio: {dominio}")
