def elementos_exclusivos(lista1, lista2):
    
    exclusivos = []

    for item in lista1:
        if item not in lista2:
            exclusivos.append(item)

    for item in lista2:
        if item not in lista1:
            exclusivos.append(item)

    return exclusivos

# --- Área de Teste ---
lista_a = [1, 2, 3, 4, 'banana']
lista_b = [3, 4, 5, 6, 'abacaxi']

resultado_exclusivos = elementos_exclusivos(lista_a, lista_b)

print("Lista A:", lista_a)
print("Lista B:", lista_b)
print("Elementos exclusivos de cada lista:", resultado_exclusivos)