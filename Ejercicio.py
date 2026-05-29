import random
# Se comienza con el def

def crear_matriz(n):
    matriz = []
    for i in range(n):
        fila = []
        for j in range(n):
            fila.append(random.randint(99, 999))
        matriz.append(fila)
    return matriz


def mostrar_matriz(matriz):
    n = len(matriz)
    for fila in matriz:
        for num in fila:
            print(f"{num:4}", end=" ")
        print()


def contar_fila(fila, inicio, fin):
    if inicio == fin:
        num = fila[inicio]
        if num % 5 == 0 or num % 7 == 0:
            return 1
        else:
            return 0
    medio = (inicio + fin) // 2
    izq = contar_fila(fila, inicio, medio)
    der = contar_fila(fila, medio + 1, fin)
    return izq + der


def contar_matriz(matriz, fila_ini, fila_fin):
    if fila_ini == fila_fin:
        n = len(matriz[fila_ini])
        return contar_fila(matriz[fila_ini], 0, n - 1)
    medio = (fila_ini + fila_fin) // 2
    arriba = contar_matriz(matriz, fila_ini, medio)
    abajo  = contar_matriz(matriz, medio + 1, fila_fin)
    return arriba + abajo
#Se tiene que ingresar el tamaño de N mediante una formula

n = int(input("Ingrese el tamaño N de la matriz (ej: 11): "))

matriz = crear_matriz(n)
#Formula necesaria
print(f"\nMatriz {n} x {n}:")
mostrar_matriz(matriz)

total = contar_matriz(matriz, 0, n - 1)

print(f"\nMultiplos de 5 o 7: {total}")
print(f"Total de elementos: {n * n}")