# Convierte de Celsius a Fahrenheit y a Kelvin, con dos decimales.

temp = (float)(input("Introduce una temperatura en Celsius (ºC): "))

# De °C a °F: °F = (°C × 9/5) + 32
# De °F a °C: °C = (°F − 32) × 5/9
# De °C a K: K = °C + 273,15
# De K a °C: °C = K − 273,15
# De °F a K: K = (°F − 32) × 5/9 + 273,15
# De K a °F: °F = (K − 273,15) × 9/5 + 32

print(f"Temperatura: {temp} ºC")
print(f"Temperatura: {(temp * 9/5) + 32} ºF")
print(f"Temperatura: {temp+ 273.15} ºK")
