import random
import time

# Algoritmo de ordenamiento por selección
def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

# Generar lista de 10.000 elementos aleatorios
lista = [random.randint(0, 1000000) for _ in range(10000)]

# Medir tiempo de ejecución
inicio = time.time()
selection_sort(lista)
fin = time.time()

print("Ordenamiento completado.")
print("Tiempo de ejecución:", fin - inicio, "segundos")
