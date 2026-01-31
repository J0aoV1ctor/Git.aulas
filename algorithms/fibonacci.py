def fibonacci(n):
    """
    Retorna a sequência de Fibonacci até n termos.
    Código gerado com auxílio do GitHub Copilot.
    """
    sequencia = [0, 1]

    for _ in range(2, n):
        sequencia.append(sequencia[-1] + sequencia[-2])

    return sequencia[:n]
