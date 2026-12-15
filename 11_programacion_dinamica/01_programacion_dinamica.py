# ===========================================================
# CONCEPTO: PROGRAMACIÓN DINÁMICA (DYNAMIC PROGRAMMING - DP)
# ===========================================================
# Técnica algorítmica que resuelve problemas complejos dividiéndolos en subproblemas
# más simples y almacenando sus resultados para evitar cálculos redundantes, reduciendo
# soluciones de tiempo exponencial O(2^n) a tiempo polinomial o lineal.


# 1. PRINCIPIOS FUNDAMENTALES
# Para aplicar Programación Dinámica deben cumplirse dos condiciones:
# - Subproblemas superpuestos (Overlapping Subproblems): Los mismos subproblemas
#   se resuelven repetidas veces durante el cálculo general.
# - Subestructura óptima (Optimal Substructure): La solución óptima del problema
#   global se construye combinando las soluciones óptimas de sus subproblemas.
#
# Patrones comunes: problemas de optimización (mínimos/máximos), conteo de formas
# y toma de decisiones secuenciales.
# Aplicaciones: rutas GPS, distancia de edición en correctores, finanzas y asignación
# de recursos (problema de la mochila / knapsack).


# 2. PROBLEMA CLÁSICO: SUBIR ESCALERAS (CLIMBING STAIRS)
# Dada una escalera de n escalones donde se puede avanzar 1 o 2 escalones por paso,
# calcular cuántas formas distintas existen para llegar a la cima.

# A) Recursión ingenua: O(2^n) tiempo | O(n) espacio (pila de llamadas)
# Recalcula múltiples veces los mismos estados (ej. n=3 se calcula dos veces para n=5).
def climb_stairs_recursive(n):
    if n <= 2:
        return n
    return climb_stairs_recursive(n - 1) + climb_stairs_recursive(n - 2)


# B) Memoización (Top-Down): O(n) tiempo | O(n) espacio
# Parte del problema principal y guarda cada resultado calculado en caché (dict)
# para reutilizarlo en O(1) si vuelve a solicitarse.
def climb_stairs_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 2:
        return n

    memo[n] = climb_stairs_memo(n - 1, memo) + climb_stairs_memo(n - 2, memo)
    return memo[n]


# C) Tabulación (Bottom-Up): O(n) tiempo | O(n) espacio
# Construye la solución iterativamente desde los casos base hacia arriba llenando
# una tabla, eliminando la sobrecarga de la pila de llamadas recursivas.
def climb_stairs_tabulation(n):
    if n <= 2:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2

    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


# D) Tabulación optimizada en espacio: O(n) tiempo | O(1) espacio
# Al depender solo de los dos estados anteriores, basta con mantener dos variables.
def climb_stairs_optimized(n):
    if n <= 2:
        return n

    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current

    return prev1


print("Subir 5 escalones (Memo):", climb_stairs_memo(5))             # 8
print("Subir 5 escalones (Tabulación):", climb_stairs_tabulation(5)) # 8
print("Subir 5 escalones (Optimizado):", climb_stairs_optimized(5))  # 8


# 3. ALGORITMO CLÁSICO: CAMBIO DE MONEDAS (COIN CHANGE)
# Determina el número mínimo de monedas necesarias para alcanzar un monto objetivo.
# - Complejidad: O(amount * len(coins)) tiempo | O(amount) espacio.

def min_coins(amount, coins):
    # Inicializar tabla con infinito (representa montos aún inalcanzables)
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0  # Caso base: 0 monedas para formar el monto 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1


print("Mínimo de monedas (monto 6, [1, 3, 4]):", min_coins(6, [1, 3, 4]))  # 2 (3 + 3)
