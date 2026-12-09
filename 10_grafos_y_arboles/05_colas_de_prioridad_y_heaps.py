# =========================================
# CONCEPTO: COLAS DE PRIORIDAD Y HEAPS
# =========================================

# 1. COLAS DE PRIORIDAD (PRIORITY QUEUES - ADT)
# - Tipo Abstracto de Datos donde cada elemento tiene una prioridad asociada.
# - A diferencia de las colas FIFO o pilas LIFO (basadas en orden de inserción),
#   extrae primero el elemento con mayor prioridad (usualmente el valor más bajo
#   o más alto según el criterio del programa).
# - Casos de uso: Rutas más cortas (Dijkstra), planificación de procesos en SO,
#   compresión de datos y gestión de redes.


# 2. MONTÍCULOS (HEAPS)
# Estructura de datos en forma de árbol binario completo que satisface la propiedad
# del heap (heap property) y se implementa internamente como un arreglo (lista)
# usando aritmética de índices para ubicar nodos padre e hijos.
#
# - Max-Heap (Montículo máximo): Cada nodo es mayor o igual que sus hijos.
#        8
#      /   \
#     7     5
#    / \
#   2   1
#
# - Min-Heap (Montículo mínimo): Cada nodo es menor o igual que sus hijos.
#        4
#      /   \
#     7     9
#    / \
#  12   15


# 3. COMPLEJIDAD TEMPORAL Y ESPACIAL (BIG O)
# - Peek (consultar raíz sin extraer): O(1) en promedio y peor caso.
# - Inserción (heappush) y Extracción (heappop): O(log n) -> Proporcional a la altura.
# - Construcción (heapify desde lista desordenada): O(n) en promedio y peor caso.
# - Búsqueda o eliminación de elemento arbitrario: O(n).
# - Espacio en memoria: O(n).


# 4. IMPLEMENTACIÓN EN PYTHON CON EL MÓDULO 'heapq' (MIN-HEAP)
# El módulo estándar 'heapq' opera directamente sobre listas manteniendo la propiedad
# de un Min-Heap (el menor elemento siempre está en el índice 0).

import heapq

my_heap = []

# Insertar elementos manteniendo la propiedad del heap: O(log n)
heapq.heappush(my_heap, 9)
heapq.heappush(my_heap, 4)
heapq.heappush(my_heap, 7)

# Consultar el mínimo sin eliminar (peek): O(1)
print("Mínimo actual:", my_heap[0])  # 4

# Extraer el elemento con mayor prioridad (menor valor): O(log n)
print("Extraído:", heapq.heappop(my_heap))  # 4

# Insertar y extraer en una sola operación (más eficiente que hacerlo por separado):
print("Push + Pop:", heapq.heappushpop(my_heap, 15))  # 7

# Convertir una lista existente en un Min-Heap in-place: O(n)
unsorted_list = [12, 4, 15, 7, 9]
heapq.heapify(unsorted_list)
print("Heapificado:", unsorted_list)  # [4, 7, 15, 12, 9]


# 5. ORDENAMIENTO POR PRIORIDAD EXPLÍCITA Y DESEMPATE
# Se almacenan tuplas (prioridad, elemento) o (prioridad, contador, elemento).
# Python compara las tuplas de izquierda a derecha; el contador evita errores
# de comparación cuando dos tareas comparten la misma prioridad y garantiza orden FIFO.

task_queue = []
heapq.heappush(task_queue, (3, 1, "Tarea baja"))
heapq.heappush(task_queue, (1, 2, "Tarea crítica 1"))
heapq.heappush(task_queue, (1, 3, "Tarea crítica 2"))
heapq.heappush(task_queue, (2, 4, "Tarea media"))

while task_queue:
    priority, order, task = heapq.heappop(task_queue)
    print(f"Prioridad {priority} (#{order}): {task}")
