texto = input("Ingresa un texto: ")

resultado = ""

for letra in texto:
    if letra not in "aeiouAEIOU":
        resultado = resultado + letra

print("Texto sin vocales:", resultado)
