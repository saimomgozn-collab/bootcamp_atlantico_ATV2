def elementos_exclusivos_com_sets(lista1, lista2):
    
    set_a = set(lista1)
    set_b = set(lista2)

    
    resultado_em_set = set_a.symmetric_difference(set_b)

    return list(resultado_em_set)

# --- Área de Teste ---

lista_a = [1, 2, 3, 4, 'banana']
lista_b = [3, 4, 5, 6, 'abacaxi']

resultado = elementos_exclusivos_com_sets(lista_a, lista_b)

print("--- Versão com Conjuntos (sets) ---")
print("Lista A:", lista_a)
print("Lista B:", lista_b)
print("Elementos exclusivos de cada lista:", resultado)