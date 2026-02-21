#Crear una funcion que de forma aleatria crea una lista de N notas
#notas (Enteras entre 0 y 5)

import random


def crearListaNotas(cantidadNotas):
    
    notas = []
    for _ in range(cantidadNotas):
        nota = random.randint(0, 5)
        notas.append(nota)
    return notas

lista = crearListaNotas(5)
