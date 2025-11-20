from inputs import *

def crear_array_nombres(cantidad_elemntos:int,inicio:any) -> list:
    array = [inicio] * cantidad_elemntos
    
    return array 



def crear_matriz(cantidad_filas:int,cantidad_columnas:int,inicio:any) -> list:
    matriz = []
    for i in range(cantidad_filas):
        fila = [inicio] * cantidad_columnas
        matriz += [fila]

    return matriz



# 1- Cragar participantes
def cargar_lista_participantes(lista_participantes:list) -> bool:
    retorno = False
    print("Cargando lista de participantes...")
    print("----------------------------------")
    print("")

    for i in range(len(lista_participantes)):
        print(f"Cargando participante {i + 1}")
        print("")
        nombre_apellido = pedir_nombre_participante("")
        lista_participantes[i] = nombre_apellido
        retorno = True

    return retorno



# 2- Cragar calificacines
def cargar_calificaciones(matriz_calificaciones:list,lista_participantes:list) -> bool:
    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0:
        for fil in range(len(matriz_calificaciones)):
            print(f"Cargando calificacion de participante {lista_participantes[fil]}")
            print("---------------------------------------------------")
            print("")
            for col in range(len(matriz_calificaciones[fil])):
                calificacion = pedir_calificacion("")
                matriz_calificaciones[fil][col] = calificacion
                retorno = True
    else: retorno = False

    return retorno  




# 3- Mostrar calificaciones y promedios de los participantes
def mostrar_calificaciones(matriz_calificaciones:list,lista_participantes:list) -> bool:
    retorno = False

    if type(matriz_calificaciones) == list and type(lista_participantes) == list and len(matriz_calificaciones) > 0 and len(lista_participantes) > 0 and len(matriz_calificaciones) == len(lista_participantes):

        for i in range(len(lista_participantes)):
            if type(matriz_calificaciones[i]) == list:
                print("")
                print(f"{mostrar_nombre_participante(lista_participantes[i])}")
                print(f"Calificacion jurado 1: {matriz_calificaciones[i][0]}")
                print(f"Calificacion jurado 2: {matriz_calificaciones[i][1]}")
                print(f"Calificacion jurado 3: {matriz_calificaciones[i][2]}")
                puntaje = sumar_fila(matriz_calificaciones,i)
                promedio = calcular_promedio(puntaje,len(matriz_calificaciones[i]))
                print(f"Promedio de calificacion del paticipante {lista_participantes[i]}: {promedio:.1f}")
                print("")
                retorno = True

    return retorno




# Divido la cadena "nombre_participante" por "nombre" y "apellido" -->> Lo muestro dentro de la funcion "mostrar_calificaciones()"
def mostrar_nombre_participante(nombre_participante:str) -> None:
    for i in range(len(nombre_participante)):
        if nombre_participante[i] == " ":
            nombre = nombre_participante[0:i]
            apellido = nombre_participante[i:]
            print(" ------------------------")
            print(f"-  Nombre: {nombre}     -")
            print(f"-  Apellido:{apellido}  -")
            print(" ------------------------")
    return ""




def sumar_fila(matriz_calificaciones: list, indice: int) -> int:
    suma_fila = 0

    if type(matriz_calificaciones) == list:
        for i in range(len(matriz_calificaciones[indice])):
            suma_fila += matriz_calificaciones[indice][i]

    return suma_fila




def calcular_promedio(acumulador:int | float,contador:int) -> int | float:
    if contador != 0:
        promedio = acumulador / contador
    else:
        promedio = 0  # Evita error si el contador es 0
    
    return promedio






# 4- Mostrar participantes con promedio >= 8 
def mostrar_promedios_mayores(matriz_calificaciones:list,lista_participantes:list) -> bool:
    if type(matriz_calificaciones) == list and type(lista_participantes) == list and len(matriz_calificaciones) > 0 and len(lista_participantes) > 0:
        retorno = True
        print("------------------------")
        print("- Promedios mayores a 8 -")
        print("------------------------")
        print("")
        for i in range(len(matriz_calificaciones)):
            puntaje = sumar_fila(matriz_calificaciones,i)
            promedio = calcular_promedio(puntaje, len(matriz_calificaciones[i]))

            if promedio >= 8:
                print(f"Participante - {lista_participantes[i]}: {promedio:.1f}")
                
                         
    else:
        retorno = False
    return retorno



# 5- Mostrar participantes con promedio >= 4 and <=7
def mostrar_promedios_menores(matriz_calificaciones:list,lista_participantes:list) -> bool:
    if type(matriz_calificaciones) == list and type(lista_participantes) == list and len(matriz_calificaciones) > 0 and len(lista_participantes) > 0:
        retorno = True
        print("---------------------------------------")
        print("- Promedios mayores a 4 y menores a 8 -")
        print("---------------------------------------")
        for i in range(len(matriz_calificaciones)):
            puntaje = sumar_fila(matriz_calificaciones,i)
            promedio = calcular_promedio(puntaje, len(matriz_calificaciones[i]))


            if promedio >= 4 and promedio < 8:
                print(f"Participante {lista_participantes[i]}: {promedio:.1f}")                     
    else:
        retorno = False
    return retorno





def sumar_columna(matriz_calificaciones:list,indice_columna:int) -> int | float:
    suma_columna = 0

    if type(matriz_calificaciones) == list:
        for i in range(len(matriz_calificaciones)):
            if type(matriz_calificaciones[i]) == list:
                suma_columna += matriz_calificaciones[i][indice_columna]
        
    return suma_columna




def calcular_minimo_columna(matriz_calificaciones:list,lista_participantes:list) -> int:
    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0:
        minimo = False   
        jurado = None 
        print(" *** Jurados mas estrictos *** ")
        print("-------------------------------")
        for col in range(len(matriz_calificaciones[0])):
            resta = sumar_columna(matriz_calificaciones,col)
            # Calculo el minimo entre las columas
            if minimo == False:
                minimo = resta
                jurado = col + 1
            else:
                if resta < minimo:
                    minimo = resta
                    jurado = col + 1
    print(f"Jurado numero {jurado} con {resta} puntos")
    promedio = calcular_promedio(resta,len(lista_participantes)) 
    print(f"Promedio de puntos: {promedio:.1f}")

                
    return minimo




def calcular_maximo_fila(matriz_calificaciones:list):
    maximo = False

    for fil in range(len(matriz_calificaciones)):
        suma = sumar_fila(matriz_calificaciones,fil)
        if maximo == False:
            maximo = suma
        else:
            if suma > maximo:
                maximo = suma
    return maximo



# 7- Mostrar ganador
def mostrar_ganador(matriz_calificaciones: list,lista_participantes:list):
    maximo = calcular_maximo_fila(matriz_calificaciones)
    ganador = None

    for i in range(len(matriz_calificaciones)):
        
            ganador = i
            break
    print("***********************")        
    print("***     GANADOR     ***")
    print("***********************")        
    print("")
    print(f"PARTICIPANTE {lista_participantes[ganador]}...")
    print(f"PUNTAJE TOTAL: {maximo}")



# 8- Buscar participantes por apellido









