def encontrar_segundo_maior(lista_numeros):
    
    numeros_unicos = list(set(lista_numeros))

    if len(numeros_unicos) < 2:
        return None 
    
    numeros_unicos.sort(reverse=True)

    segundo_maior = numeros_unicos[1]

    return segundo_maior


# --- Área de Teste ---

lista1 = [1, 5, 2, 8, 7, 3]
print(f"Na lista {lista1}, o segundo maior é: {encontrar_segundo_maior(lista1)}")

lista2 = [10, 5, 10, 8, 9, 8]
print(f"Na lista {lista2}, o segundo maior é: {encontrar_segundo_maior(lista2)}")

lista3 = [5, 5, 5, 5]
print(f"Na lista {lista3}, o segundo maior é: {encontrar_segundo_maior(lista3)}")

lista4 = [7]
print(f"Na lista {lista4}, o segundo maior é: {encontrar_segundo_maior(lista4)}")

lista5 = []
print(f"Na lista {lista5}, o segundo maior é: {encontrar_segundo_maior(lista5)}")