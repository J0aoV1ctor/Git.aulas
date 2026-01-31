def binary_search(lista, alvo):
    """
    Busca Binária em uma lista ordenada.
    Implementação baseada em sugestão do GitHub Copilot.
    """
    inicio = 0
    fim = len(lista) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == alvo:
            return meio
        elif lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1

    return -1
