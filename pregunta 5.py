pares = 0
impares = 0
#si se desea continuar se debe presionar s
continuar = "s"

while continuar.lower() == "s":
    numero = int(input("Ingrese un número: "))
    
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1
    continuar = input("¿Desea ingresar otro número? (s/n): ")

print("\nResultados:")
print("Cantidad de números pares:", pares)
print("Cantidad de números impares:", impares)