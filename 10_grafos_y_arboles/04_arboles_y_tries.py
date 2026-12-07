# ==============================================
# CONCEPTO: ÁRBOLES Y TRIES
# ==============================================

# 1. ÁRBOLES (TREES)
# Un árbol es un grafo no lineal, conectado y acíclico (sin ciclos ni bucles)
# que organiza los nodos de forma jerárquica.
#
# Estructura de árbol usada en la terminología[cite: 5]:
#        A
#      /   \
#     B     C
#          / \
#         D   E
#
# Terminología clave:
# - Raíz (Root): Nodo superior sin padre (A). Punto de inicio para recorridos (BFS/DFS).
# - Padre / Hijo: Nodo conectado inmediatamente por encima o por debajo en la jerarquía.
# - Hoja (Leaf): Nodo terminal sin hijos (B, D, E).
# - Subárbol: Sección de un árbol que constituye un árbol válido por sí mismo (ej. C, D, E).
# - Profundidad (Depth): Número de aristas desde la raíz hasta el nodo (D tiene profundidad 2).
# - Altura (Height): Camino más largo desde el nodo hasta una hoja (C tiene altura 1).
#   La altura del árbol es la altura de su raíz.
# - Grado (Degree): Cantidad de hijos directos que posee un nodo (B = 0, C = 2).


# 2. ÁRBOL BINARIO Y ÁRBOL BINARIO DE BÚSQUEDA (BST)
# - Árbol Binario: Cada nodo tiene como máximo 2 hijos (izquierdo y derecho).
# - Árbol Binario de Búsqueda (BST): Árbol binario ordenado donde, para cada nodo:
#   * Todos los valores del subárbol izquierdo son menores que el nodo.
#   * Todos los valores del subárbol derecho son mayores que el nodo.
# - Árbol Balanceado: Las alturas de los subárboles izquierdo y derecho de cada nodo
#   son similares, garantizando eficiencia en búsqueda, inserción y eliminación.

class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def insert(self, new_value):
        if new_value < self.value:
            if self.left is None:
                self.left = BSTNode(new_value)
            else:
                self.left.insert(new_value)
        elif new_value > self.value:
            if self.right is None:
                self.right = BSTNode(new_value)
            else:
                self.right.insert(new_value)

    def search(self, target):
        if target == self.value:
            return True
        if target < self.value and self.left:
            return self.left.search(target)
        if target > self.value and self.right:
            return self.right.search(target)
        return False


bst = BSTNode(10)
for num in [5, 15, 3, 7]:
    bst.insert(num)

print("¿Existe 7 en el BST?:", bst.search(7))   # True
print("¿Existe 12 en el BST?:", bst.search(12)) # False


# 3. TRIES (ÁRBOLES DE PREFIJOS)
# Estructura en forma de árbol diseñada para almacenar y consultar conjuntos de cadenas.
#
# Estructura de trie usada en el ejemplo ("top", "tea", "ten")[cite: 6]:
#       Root
#        |
#        t
#       / \
#      o   e
#      |  / \
#     [p][a][n]   ([] = marcador de fin de palabra)
#
# - Nodo raíz: Representa una cadena vacía (sin carácter asignado).
# - Nodos internos: Cada nodo almacena un único carácter; el camino desde la raíz
#   define un prefijo. Los prefijos compartidos ("te" en "tea" y "ten") reutilizan
#   los mismos nodos en memoria.
# - Fin de palabra: Marcador booleano en el nodo donde termina una palabra completa.
# - Complejidad temporal (L = longitud de la palabra): O(L) para inserción y búsqueda.
# - Casos de uso: Autocompletado, diccionarios y correctores ortográficos.

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


trie = Trie()
for word in ["top", "tea", "ten"]:
    trie.insert(word)

print("¿Existe 'tea'?:", trie.search("tea"))          # True
print("¿Existe 'te'?:", trie.search("te"))            # False (es prefijo, no palabra completa)
print("¿Prefijo 'te'?:", trie.starts_with("te"))      # True
