# ========================================================
# CONCEPTO: BÚSQUEDA EN ANCHURA Y EN PROFUNDIDAD
# ========================================================
# Recorrer (traversing) un grafo o árbol consiste en visitar sistemáticamente cada
# nodo para procesarlo o buscar valores sin omitir ninguno.
# Estructura de árbol usada en los ejemplos:
#        A
#      /   \
#     B     C
#    / \   / \
#   D   E F   G

from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}


# 1. BÚSQUEDA EN ANCHURA (BREADTH-FIRST SEARCH - BFS)
# - Estrategia: Explora todos los vecinos del nivel actual antes de bajar al siguiente nivel.
# - Estructura: Usa una Cola (Queue - FIFO) para procesar los nodos en orden de llegada.
# - Uso ideal: Encontrar el camino más corto (menor número de aristas) en grafos no ponderados.
# - Consideración: Puede consumir bastante memoria si un nivel contiene demasiados nodos.
# - Orden de visita en el árbol: A -> B -> C -> D -> E -> F -> G

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


print("BFS:", bfs(graph, 'A'))  # ['A', 'B', 'C', 'D', 'E', 'F', 'G']


# 2. BÚSQUEDA EN PROFUNDIDAD (DEPTH-FIRST SEARCH - DFS)
# - Estrategia: Avanza por cada rama tan profundo como sea posible hasta llegar a un
#   callejón sin salida antes de retroceder (backtracking).
# - Estructura: Usa una Pila (Stack - LIFO) explícita o la pila de llamadas mediante recursión.
# - Uso ideal: Detectar ciclos, hallar componentes conectados y resolver laberintos.
# - Limitación: No garantiza encontrar el camino más corto en grafos no ponderados.
# - Orden de visita en el árbol: A -> B -> D -> E -> C -> F -> G

def dfs_iterative(graph, start):
    visited = {start}
    stack = [start]
    order = []

    while stack:
        node = stack.pop()
        order.append(node)

        # Se apilan en orden inverso para visitar primero el hijo izquierdo (LIFO)
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

    return order


def dfs_recursive(graph, node, visited=None, order=None):
    if visited is None:
        visited = set()
        order = []

    visited.add(node)
    order.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, order)

    return order


print("DFS iterativo:", dfs_iterative(graph, 'A'))  # ['A', 'B', 'D', 'E', 'C', 'F', 'G']
print("DFS recursivo:", dfs_recursive(graph, 'A'))  # ['A', 'B', 'D', 'E', 'C', 'F', 'G']
