cantidad = float(input("¿Cantidad a invertir? "))
interes = float(input("¿Interés porcentual anual? "))
anos = int(input("¿Número de años? "))

for i in range(1, anos + 1):
    cantidad *= 1 + interes / 100
    print(f"Capital tras el año {i}: {cantidad:.2f}€")