from funciones import *
from inputs import *
import os


# lista_participantes = ["Julio Mansilla","Luis Fernandez","Marcos Navarro","Matias Almeyda","Juan Cruz","Leo Leon"]

# matriz_calificaciones = [
#     [5,5,4],
#     [8,8,9],
#     [9,8,6],
#     [1,1,2],
#     [5,5,6],
#     [10,9,7]
# ]


mostrar_menu()
lista_participantes = crear_array_nombres(6,"")
matriz_calificaciones = crear_matriz(6,3,0)

participantes = False
calificaciones = False


while True:
    opcion = pedir_opcion("")

    if opcion == 1:
        if cargar_lista_participantes(lista_participantes) == True:
            print("participantes cargados con exito!")
            participantes = True
    elif opcion == 2 and participantes == True:
        if cargar_calificaciones(matriz_calificaciones,lista_participantes)== True:
            print("Calificaciones cargadas con exito!")
            calificaciones = True
    elif opcion == 3 and participantes == True and calificaciones == True:
        if mostrar_calificaciones(matriz_calificaciones,lista_participantes) == True:
            print("")
    elif opcion == 4 and participantes == True and calificaciones == True:
        if mostrar_promedios_menores(matriz_calificaciones,lista_participantes) == True:
            print("")
    elif opcion == 5 and participantes == True and calificaciones == True:
        if mostrar_promedios_mayores(matriz_calificaciones,lista_participantes) == True:
            print("")
    elif opcion == 6 and participantes == True and calificaciones == True:
        calcular_minimo_columna(matriz_calificaciones,lista_participantes)
        print("")
    elif opcion == 7 and participantes == True and calificaciones == True:
        mostrar_ganador(matriz_calificaciones,lista_participantes)
    elif opcion == 8:
        print("Saliendo del Sistema...")
        break

    print("")
    input("Presione cualquier tecla para continuar...")
    os.system("cls")
    mostrar_menu() 