#Declarar una funcion que permita crear una lista de N estudiantes

def crearListaEstudiantes(cantidadEstudiantes):
    estudiantes=[]
    for _ in range(cantidadEstudiantes):
        estudiante={}
        estudiante["id"] = input("Ingrese el ID del estudiante: ")
        estudiante["documento"] = input("Ingrese el documento del estudiante: ")
        estudiante["nombres"] = input("Ingrese el nombre del estudiante: ")
        estudiante["correo"] = input("Ingrese el correo del estudiante: ")
        estudiante["telefono"] = input("Ingrese el telefono del estudiante: ")
        estudiante["promedio"] = input("Ingrese el promedio del estudiante: ")
        estudiante["semestre"] = input("Ingrese el semestre del estudiante: ")
        estudiante["esBecado"] = input("Ingrese si es becado (si/no): ")

        estudiantes.append(estudiante)
    return estudiantes

#Invocando la funcion

lista = crearListaEstudiantes(1)
print(lista)