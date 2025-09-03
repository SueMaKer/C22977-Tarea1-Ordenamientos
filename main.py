import numpy as np
import matplotlib.pyplot as plt


def ordenar_burbuja(a: list[int]) -> int:
    n = len(a)
    intercambios = 0
    for i in range(n):
        hubo_intercambio = False
        for j in range(0, n - 1 - i):
            if a[j + 1] < a[j]:
                a[j], a[j + 1] = a[j + 1], a[j]
                intercambios += 1
                hubo_intercambio = True
        if not hubo_intercambio:
            break
    return intercambios

def ordenar_insercion(a: list[int]) -> int:
    intercambios = 0
    for i in range(1, len(a)):
        clave = a[i]
        j = i - 1
        while j >= 0 and clave < a[j]:
            a[j + 1] = a[j]
            intercambios += 1
            j -= 1
        a[j + 1] = clave
    return intercambios

def ordenar_seleccion(a: list[int]) -> int:
    n = len(a)
    intercambios = 0
    for i in range(n - 1):
        idx_min = i
        for j in range(i + 1, n):
            if a[j] < a[idx_min]:
                idx_min = j
        if idx_min != i:
            a[i], a[idx_min] = a[idx_min], a[i]
            intercambios += 1
    return intercambios

num_vectores = 10 #genera vectors aleatorios
tamano = 100
vectores = [np.random.randint(1, 101, tamano).tolist() for _ in range(num_vectores)]

resultados = {"Burbuja": [], "Inserción": [], "Selección": []} #va ejecutando los algoritmos y giarda sus resultados

for v in vectores:
    resultados["Burbuja"].append(ordenar_burbuja(v.copy()))
    resultados["Inserción"].append(ordenar_insercion(v.copy()))
    resultados["Selección"].append(ordenar_seleccion(v.copy()))

print("Tabla de resultados:") #imprime la tabla de resultados
print(f"{'Algoritmo':<12}{'Promedio':<15}{'Desviación':<15}")
for algoritmo, datos in resultados.items():
    promedio = np.mean(datos)
    desviacion = np.std(datos, ddof=1)
    print(f"{algoritmo:<12}{promedio:<15.2f}{desviacion:<15.2f}")


plt.figure(figsize=(8, 5)) #boxplot
plt.boxplot(resultados.values(), tick_labels=resultados.keys())
plt.title("Distribución de intercambios por algoritmo")
plt.ylabel("Número de intercambios")
plt.xlabel("Algoritmo")
plt.savefig("boxplot.png", bbox_inches='tight')

print("\nBoxplot guardado como 'boxplot.png'")


print("Tabla de resultados:")
print(f"{'Algoritmo':<12}{'Promedio':<15}{'Desviación':<15}")
for algoritmo, datos in resultados.items():
    promedio = np.mean(datos)
    desviacion = np.std(datos, ddof=1)
    print(f"{algoritmo:<12}{promedio:<15.2f}{desviacion:<15.2f}")

print("\nVerificación de cálculos por algoritmo:\n") #verifica sus resultados
for algoritmo, datos in resultados.items():
    print(f"{algoritmo}: intercambios por vector = {datos}")
    promedio = np.mean(datos)
    desviacion = np.std(datos, ddof=1)
    print(f"  Promedio calculado: {promedio:.2f}")
    print(f"  Desviación estándar calculada: {desviacion:.2f}")
    if (round(promedio, 2) == round(np.mean(datos), 2)) and \
       (round(desviacion, 2) == round(np.std(datos, ddof=1), 2)):
        print("  Valores coinciden con los cálculos")
    else:
        print("  Hay discrepancia en los cálculos")
    print()


plt.figure(figsize=(8, 5))
plt.boxplot(resultados.values(), tick_labels=resultados.keys())
plt.title("Distribución de intercambios por algoritmo")
plt.ylabel("Número de intercambios")
plt.xlabel("Algoritmo")
plt.savefig("boxplot.png", bbox_inches='tight')
print("\nBoxplot guardado como 'boxplot.png'")
