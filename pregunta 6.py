
alumnos = []
n = int(input("¿Cuántos alumnos desea ingresar?: "))
for i in range(n):
    print(f"\nAlumno {i+1}:")
    nombre = input("Ingrese el nombre del alumno: ")
    
    notas = []
    for j in range(3):
        nota = int(input(f"Ingrese la nota {j+1}: "))
        notas.append(nota)

    alumno = {
        "Alumno": nombre,
        "Notas": notas
    }
    alumnos.append(alumno)

print("\nListado de alumnos y sus notas:")
for alumno in alumnos:
    print(f"Alumno: {alumno['Alumno']}, Notas: {alumno['Notas']}")
