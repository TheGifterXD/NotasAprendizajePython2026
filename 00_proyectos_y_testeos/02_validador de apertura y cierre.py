def validador(cadena):
    pila = []
    parejas = {')': '(', '}': '{', ']': '['}

    for char in cadena:
        if char not in parejas:
            pila.append(char)
        elif not pila or pila.pop() != parejas[char]:
            return False

    return not pila
