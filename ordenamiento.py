


lista_numeros = [12,1,4,45]

print(f"Lista de numeros antes de ordenar {lista_numeros}")

for i in range(len(lista_numeros) -1):
    for j in range(i + 1, len(lista_numeros)):
        numero_izquerda = lista_numeros[i]
        numero_derecha = lista_numeros[j]

        if lista_numeros[i] < lista_numeros[j]:
            temporal = lista_numeros[i]
            lista_numeros[i] = lista_numeros[j]
            lista_numeros[j] = temporal

print(lista_numeros)