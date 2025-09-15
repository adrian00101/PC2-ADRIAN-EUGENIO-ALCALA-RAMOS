meses = [
    "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
]
fecha = input("Ingresa una fecha (ej: 9/8/1636 o Septiembre 8, 1636): ")
#Caso1: formato con /
if "/" in fecha:
    mes, dia, anio = fecha.split("/")
    mes = int(mes)
    dia = int(dia)
    anio = int(anio)
#Caso 2 formato con nombre del mes
else:
    partes = fecha.replace(",", "").split()
    mes_texto = partes[0]
    dia = int(partes[1])
    anio = int(partes[2])
    mes = meses.index(mes_texto) + 1
    
print(f"{anio}-{mes:02}-{dia:02}")

#ingresar una fecha por ejemplo 19/12/2025

