# Cuenta atrás desde un número hasta 0 con `while`, y al final escribe «¡Despegue!».

n = (int)(input("Introduce un número entero para la cuenta atrás: "))

if n >= 0:
    while n >= 0:
        print(f"Segundos para despegar: {n}")
        n -= 1
    print("Despegue!")
else:
    print("No puedes introducir números negativos")
