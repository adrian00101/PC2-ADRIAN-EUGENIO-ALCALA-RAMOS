n = int(input("Ingresa un número entero no negativo: "))

if n < 0:
    print("El factorial no está definido para números negativos.")
else:
    resultado = 1
    i = 1
    while i <= n:
        resultado = resultado * i
        i = i + 1
    print("El factorial de", n, "es:", resultado)
