def eh_primo(numero):
    """um número é primo."""
    if numero <= 1:
        return False
    for i in range(2, numero):
        if numero % i == 0:
            return False
    return True

def filtrar_primos(lista_de_numeros):
   
    numeros_primos = []
    for numero in lista_de_numeros:
        if eh_primo(numero):
            numeros_primos.append(numero)
    return numeros_primos

# --- Área de Teste ---
lista_exemplo = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 29]
primos_encontrados = filtrar_primos(lista_exemplo)

print("A lista original é:", lista_exemplo)
print("Os números primos encontrados foram:", primos_encontrados)