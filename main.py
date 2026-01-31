from algorithms.bubble_sort import bubble_sort
from algorithms.binary_search import binary_search
from algorithms.fibonacci import fibonacci

numeros = [64, 34, 25, 12, 22, 11, 90]
print("Lista ordenada:", bubble_sort(numeros))

print("Busca binária:", binary_search([1, 3, 5, 7, 9], 7))

print("Fibonacci:", fibonacci(10))
