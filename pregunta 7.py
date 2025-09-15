# verificamos si el numero es primo medianjte def
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Ahora calculamos la sumad de los numeros menores a 100
suma = 0
for j in range(2, 100):
    if es_primo(j):
        suma += j

print("La suma de los números primos menores que 100 es:", suma)
