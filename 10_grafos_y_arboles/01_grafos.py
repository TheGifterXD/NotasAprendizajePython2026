# ===============================
# CONCEPTO: TIPOS DE GRAFOS 
# ===============================
# Un grafo es una estructura de datos no lineal utilizada para modelar redes,
# relaciones o conexiones entre entidades (redes sociales, rutas de transporte,
# sistemas de recomendación, telecomunicaciones).


# 1. COMPONENTES FUNDAMENTALES
# - Nodos (Vértices): Representan las entidades u objetos del modelo (ej. ciudades, usuarios).
# - Aristas (Edges): Representan las conexiones o relaciones entre pares de nodos.
# - Nodos adyacentes: Dos nodos conectados directamente por una misma arista.


# 2. CLASIFICACIÓN DE GRAFOS
# - Grafo no dirigido (Undirected): Las aristas no tienen dirección; toda conexión
#   es bidireccional (A -- B implica ir de A a B y de B a A).
# - Grafo dirigido (Directed / Digraph): Las aristas tienen un sentido único indicado
#   por flechas (A -> B no implica B -> A). Para bidireccionalidad se usan dos aristas.
# - Grafo etiquetado en vértices/aristas: Asocia identificadores, metadatos o descripciones
#   a los nodos (ej. coordenadas) o a las conexiones.
# - Grafo ponderado (Weighted): Tipo de grafo con etiquetas numéricas en sus aristas
#   que representan un costo, distancia o tiempo comparable aritméticamente.
# - Grafo cíclico: Contiene al menos un ciclo (un camino cerrado que permite partir
#   de un nodo y regresar a él siguiendo las aristas).
# - Grafo dirigido acíclico (DAG): Grafo dirigido sin ciclos; el flujo unidireccional
#   impide volver al punto de partida (usado en dependencias y control de versiones).
# - Grafo desconectado: Contiene dos o más subgrafos (componentes) aislados sin
#   ninguna arista que los comunique entre sí.


# 3. REPRESENTACIÓN BÁSICA EN PYTHON (LISTA DE ADYACENCIA)
# Un diccionario donde cada clave es un nodo y su valor almacena sus nodos vecinos
# (o un diccionario interno con pesos en el caso de grafos ponderados).

# Grafo no dirigido y no ponderado:
undirected_graph = {
    'A': ['B'],
    'B': ['A', 'C', 'D'],
    'C': ['B', 'D'],
    'D': ['B', 'C', 'E'],
    'E': ['D']
}

# Grafo dirigido y ponderado (nodo -> {vecino: peso}):
weighted_digraph = {
    'A': {'B': 4},
    'B': {'C': 2, 'D': 3},
    'C': {'D': 1},
    'D': {'E': 5},
    'E': {}
}

print("Vecinos de B:", undirected_graph['B'])           # ['A', 'C', 'D']
print("Costo de B a D:", weighted_digraph['B']['D'])    # 3
