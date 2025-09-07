def ordenar_por_nome(lista_de_pessoas):
    
    lista_ordenada = sorted(lista_de_pessoas, key=lambda pessoa: pessoa[0])

    return lista_ordenada

# --- Área de Teste ---
pessoas = [
    ('Carlos', 42),
    ('Ana', 23),
    ('Zeca', 19),
    ('Beatriz', 31),
    ('Daniel', 5)
]

pessoas_ordenadas = ordenar_por_nome(pessoas)

print("Lista original:")
print(pessoas)
print("-" * 20) 
print("Lista ordenada por nome:")
print(pessoas_ordenadas)