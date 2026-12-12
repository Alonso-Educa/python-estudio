# Proyecto 1 · Calculadora de cuentas y propinas

## Objetivo

Un programa de consola que reparte la cuenta de un restaurante entre varias personas y muestra un ticket claro.

**Qué practicas:** `input`, conversiones, operadores, f-strings, cadenas.

## Archivo a crear

`proyecto/cuentas.py`

## Requisitos mínimos (Fase 1)

1. Pide el nombre del local, el importe total de la cuenta, el porcentaje de propina y el número de comensales.
2. Calcula la propina, el total con propina y lo que paga cada comensal.
3. Muestra un ticket con este formato (los números deben estar alineados a la derecha y con dos decimales):

```
==============================
         LA TABERNA
==============================
Cuenta:            84.50 €
Propina (10%):      8.45 €
Total:             92.95 €
Comensales:             4
------------------------------
Cada uno paga:     23.24 €
==============================
```

## Fase 2 · Mejoras

- Pide los nombres de tres comensales y muéstralos en el ticket.
- Redondea de modo que la suma de lo que pagan todos **nunca sea menor** que el total (pista: `math.ceil` sobre céntimos).
- Muestra la diferencia que queda por el redondeo.

## Fase 3 · Extensiones opcionales

- Añade IVA: la cuenta que se pide es sin IVA y el ticket desglosa base, IVA y total.
- Convierte el total a otra moneda con una cotización que pida el usuario.
- Muestra el importe en céntimos como entero y a continuación desglosado en billetes y monedas.

## Cómo sabes que está terminado

- No hay errores con entradas normales.
- Los números salen con dos decimales y alineados.
- El código tiene nombres de variables claros y un comentario en cada bloque.
- Tienes un `README.md` en la carpeta del proyecto (usa `plantillas/README_proyecto.md`).

## Qué te debe quedar tras hacerlo

Entradas con `input`, operaciones aritméticas, formato de cadenas y primeras pruebas. Si algo te ha costado, anótalo en `docs/registro_de_progreso.md`.
