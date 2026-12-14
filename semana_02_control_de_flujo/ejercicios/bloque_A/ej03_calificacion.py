# Convierte una nota (0-10) en calificación: suspenso, aprobado, notable o sobresaliente. Rechaza notas fuera de rango.

nota = float(input("Introduce una nota: "))

if 0 <= nota < 5:
    print(f"Tu calificación, {nota}, es un suspenso")
elif 5 <= nota < 7:
    print(f"Tu calificación, {nota}, es un aprobado")
elif 7 <= nota < 9:
    print(f"Tu calificación, {nota}, es un notable")
elif 9 <= nota <= 10:
    print(f"Tu calificación, {nota}, es un sobresaliente")
else:
    print(f"Tu calificación, {nota}, no es correcta")
