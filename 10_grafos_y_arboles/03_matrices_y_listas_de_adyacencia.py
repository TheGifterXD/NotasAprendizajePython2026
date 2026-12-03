# ==========================================================
# CONCEPTO: MATRICES DE ADYACENCIA Y LISTAS DE ADYACENCIA
# ==========================================================
# Existen dos estructuras principales para representar grafos en código.
# Grafo de referencia (no dirigido):
#   A conectado con B, C, D
#   B conectado con A, D
#   C conectado con A
#   D conectado con A, B


# 1. MATRIZ DE ADYACENCIA (ADJACENCY MATRIX)
# - Estructura: Arreglo bidimensional (V x V) donde filas y columnas representan vértices.
# - Valores:
#   * Grafo no ponderado: 1 indica que existe arista; 0 indica ausencia de conexión.
#   * Grafo ponderado: Almacena el peso numérico de la arista.
#   * Diagonal principal (matrix[i][i]): Indica si el nodo tiene un bucle propio (self-loop).
# - Complejidad (V = vértices):
#   * Verificar si existe arista entre i y j: O(1) -> Acceso directo matrix[i][j].
#   * Encontrar todos los vecinos de un nodo: O(V) -> Requiere recorrer toda la fila.
#   * Espacio en memoria: O(V²) -> Ineficiente para grafos dispersos (pocas aristas).
# - Uso ideal: Grafos densos (muchas aristas) o consultas frecuentes de adyacencia directa.

#      A  B  C  D
# A   [0, 1, 1, 1]
# B   [1, 0, 0, 1]
# C   [1, 0, 0, 0]
# D   [1, 1, 0, 0]

adjacency_matrix = [
    [0, 1, 1, 1],  # Vecinos de A (índice 0): B, C y D
    [1, 0, 0, 1],  # Vecinos de B (índice 1): A y D
    [1, 0, 0, 0],  # Vecinos de C (índice 2): A
    [1, 1, 0, 0]   # Vecinos de D (índice 3): A y B
]

# Verificar conexión entre A (0) y D (3) en O(1):
print(adjacency_matrix[0][3] == 1)  # True


# 2. LISTA DE ADYACENCIA (ADJACENCY LIST)
# - Estructura: Diccionario o arreglo donde cada nodo almacena únicamente la lista
#   real de sus nodos vecinos conectados.
# - Complejidad (V = vértices, E = aristas):
#   * Espacio en memoria: O(V + E) -> No desperdicia memoria en conexiones inexistentes.
#   * Obtener todos los vecinos de un nodo: O(1) -> Acceso directo a la lista del nodo.
#   * Verificar si existe una arista específica: O(V) en el peor caso -> Requiere buscar
#     dentro de la lista de vecinos del nodo.
# - Uso ideal: Grafos dispersos (la mayoría de redes del mundo real).

# Implementación con diccionario (claves = etiquetas de nodos):
adjacency_list_dict = {
    'A': ['B', 'C', 'D'],
    'B': ['A', 'D'],
    'C': ['A'],
    'D': ['A', 'B']
}

# Implementación con lista 2D (índices = nodos 0..3):
adjacency_list_arr = [
    ['B', 'C', 'D'],  # Vecinos de A (índice 0)
    ['A', 'D'],       # Vecinos de B (índice 1)
    ['A'],            # Vecinos de C (índice 2)
    ['A', 'B']        # Vecinos de D (índice 3)
]

print(adjacency_list_dict['A'])        # ['B', 'C', 'D']
print('D' in adjacency_list_dict['A']) # True
