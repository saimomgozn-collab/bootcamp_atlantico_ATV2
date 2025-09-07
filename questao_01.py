def filtrar_impares(lista_de_numeros):
    
    numeros_impares = []

    for numero in lista_de_numeros:
        if numero % 2 != 0:
            numeros_impares.append(numero)

    return numeros_impares

# --- Área de Teste ---
minha_lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
resultado = filtrar_impares(minha_lista)

print("A lista original é:", minha_lista)
print("Os números ímpares são:", resultado)