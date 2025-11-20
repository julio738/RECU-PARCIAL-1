import os

def mostrar_menu() -> None:
    
    print("************************************************************************")
    print("************************************************************************")
    print("** Opcion 1- Cargar nombre y apellido del participante:")
    print("** Opcion 2- Cargar calificaciones")
    print("** Opcion 3- Mostrar calificaciones")
    print("** Opcion 4- Mostrar participantes con promedio mayor a 4 (4 / 7)")
    print("** Opcion 5- Mostrar participantes con promedio mayor a 8 (8 / 10)")
    print("** Opcion 6- Jurado mas estricto")
    print("** Opcion 7- Mostrar ganador")
    print("** Opcion 8- Salir")
    print("** Opcion 9- Salir")
    print("************************************************************************")
    print("************************************************************************")
    print("")


# OK
def pedir_opcion(opcion) -> int:
    while True:
        opcion = input("Ingrese la opción deseada (1-9): ")
        print("")

        # Validar que no esté vacío
        if len(opcion) == 0:
            print("ERROR! - DEBE INGRESAR UNA OPCIÓN ENTRE 1 - 9.")
            print("")
            continue

        bandera_valido = True

        # Validar que todos los caracteres sean números (usando ASCII)
        for i in range(len(opcion)):
            if ord(opcion[i]) < 48 or ord(opcion[i]) > 57:
                print("ERROR! - SOLO SE PERMITEN NÚMEROS.")
                print("")
                bandera_valido = False
                break

        if bandera_valido == False:
            continue  # vuelve al principio del while para pedir de nuevo

        opcion = int(opcion)

        # Validar rango permitido
        if opcion < 1 or opcion > 9:
            print("ERROR! - DEBE INGRESAR UNA OPCIÓN ENTRE 1 Y 9.")
            print("")
            continue

        # Si llega hasta acá, todo está bien
        print(f"La opción seleccionada es {opcion}")
        print("")
        break

    return opcion


# OK
def pedir_nombre_participante(nombre_participante:str) -> str:
    while True:
    
        nombre_participante = input("Ingrese el nombre y el apellido del participante: ")

        if len(nombre_participante) > 2:
            print("Nombre cargado exitosamente!")
            print("")
            break
        else:
            print("El nombre debe tener al manos tres caractereres")
            print("")
        
    return nombre_participante
            
        
        


def pedir_calificacion(calificacion: int) -> int:
    while True:
        calificacion = input("Ingrese su calificación (1 - 10): ")
        # Verificar que no esté vacío
        if len(calificacion) == 0:
            print("ERROR! - DEBE INGRESAR UNA CALIFICACIÓN.\n")
            continue

        bandera_valido = True

        # Verificar que todos los caracteres sean dígitos (usando ASCII)
        for i in range(len(calificacion)):
            if ord(calificacion[i]) < 48 or ord(calificacion[i]) > 57:
                print("ERROR! - SOLO SE PERMITEN NÚMEROS.\n")
                bandera_valido = False
                break

        if bandera_valido == False:
            continue

        calificacion = int(calificacion)

        # Validar rango permitido
        if calificacion < 1 or calificacion > 10:
            print("ERROR! - LA CALIFICACIÓN DEBE ESTAR ENTRE 1 Y 10.\n")
            continue

        # Si llega hasta acá, todo está bien
        print(f"Calificacion cargada con exito!")
        print("")

        break

    return calificacion



           


    



#def cargar_respuesta() -> None:
#    respuesta = input("¿Confirma la lista de participantes? - Presione si para confirmar o no para volver al inicio!...")
#    if respuesta != "si" and respuesta != "no":
#        print("Debe ingresar (si / no)")
#        respuesta = input("¿Confirma la lista de participantes? - Presione si para confirmar o no para volver al inicio!...")
        
