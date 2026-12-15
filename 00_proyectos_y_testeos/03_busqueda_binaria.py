def busqueda_binaria(arr, objetivo):
    bajo = 0
    alto = len(arr) - 1

    while bajo <= alto:
        medio = (bajo + alto) // 2

        if arr[medio] == objetivo:
            return medio
        elif arr[medio] < objetivo:
            bajo = medio + 1
        else:
            alto = medio - 1

    return -1

print(busqueda_binaria([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3))