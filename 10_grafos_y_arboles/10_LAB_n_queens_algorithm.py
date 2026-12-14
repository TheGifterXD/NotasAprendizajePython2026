def solve_n_queens(n):
    if n < 1:
        return []
    
    solutions = []
    board = []
    
    def is_safe(current_board, col):
        row = len(current_board)
        for r, c in enumerate(current_board):
            if c == col or abs(row - r) == abs(col - c):
                return False
        return True
    
    def backtrack():
        if len(board) == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if is_safe(board, col):
                board.append(col)
                backtrack()
                board.pop()

    backtrack()
    return solutions
