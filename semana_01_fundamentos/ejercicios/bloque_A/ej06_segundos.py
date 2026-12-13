import datetime

# Convierte un número de segundos a formato `hh:mm:ss` (por ejemplo, 3725 → `01:02:05`).

total = (int)(
    input("Introduce un número de segundos para pasarlo a formato `hh:mm:ss`: ")
)

# usando divmod se obtiene el valor truncado y resto de hacer la división entre 2 numeros
hor, resto = divmod(total, 3600)
min, seg = divmod(resto, 60)

print(f"{hor:02d}:{min:02d}:{seg:02d}")
