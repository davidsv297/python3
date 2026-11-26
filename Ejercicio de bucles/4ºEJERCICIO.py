numero = int(input("Introduce un número entero positivo: "))

# Recorremos desde 'numero' hasta 0, restando 1 en cada vuelta
for i in range(numero, -1, -1):
    if i > 0:
        print(i, end=", ")
    else:
        print(i)