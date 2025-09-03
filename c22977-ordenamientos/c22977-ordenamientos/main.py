import random
import numpy as np
import matplotlib.pyplot as plt

# -----------------------
# Algoritmos de ordenamiento con contador de intercambios
# -----------------------

def bubble_sort(arr):
    arr = arr.copy()
    swaps = 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
    return arr, swaps


def insertion_sort(arr):
    arr = arr.copy()
    swaps = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            swaps += 1
            j -= 1
        arr[j + 1] = key
    return arr, swaps


def selection_sort(arr):
    arr = arr.copy()
    swaps = 0
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1
    return arr, swaps

# -----------------------
# Generar 10 vectores aleatorios de tamaño 100
# -----------------------
vectores = [[random.randint(1, 100) for _ in range(100)] for _ in range(10)]

# -----------------------
# Aplicar algoritmos y guardar intercambios
# -----------------------
algoritmos = {
    "Burbuja": bubble_sort,
    "Inserción": insertion_sort,
    "Selección": selection_sort
}

resultados = {nombre: [] for nombre in algoritmos}

for nombre, funcion in algoritmos.items():
    for v in vectores:
        _, swaps = funcion(v)
        resultados[nombre].append(swaps)

# -----------------------
# Calcular promedio y desviación estándar
# -----------------------
print("Tabla de resultados:")
print("{:<12} {:<15} {:<15}".format("Algoritmo", "Promedio", "Desviación"))
for nombre, valores in resultados.items():
    promedio = np.mean(valores)
    desviacion = np.std(valores)
    print("{:<12} {:<15.2f} {:<15.2f}".format(nombre, promedio, desviacion))

# -----------------------
# Boxplot
# -----------------------
plt.boxplot(resultados.values(), labels=resultados.keys())
plt.title("Número de intercambios por algoritmo")
plt.ylabel("Intercambios")
plt.show()

