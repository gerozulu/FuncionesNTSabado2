#Crear una funcion que reciba una lista de numeros enteros
#y calcule su promedio para retornarlo
import funcionDos
def calcularPromedio(lista):

    
    if len(lista) == 0:
        return 0
    suma = sum(lista)
    promedio = suma / len(lista)
    
    return promedio
notas = funcionDos.crearListaNotas(5)
promedio = calcularPromedio(notas)
print("Las notas son:", notas)
print("El promedio es:", promedio)