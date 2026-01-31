def bubble_sort(lista):
    """
    Algoritmo de ordenação Bubble Sort.
    Código sugerido inicialmente pelo GitHub Copilot
    e ajustado para melhor legibilidade.
    """
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista
