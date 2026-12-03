def hanoi_solver(disks):

    source = list(range(disks, 0, -1))
    auxiliary = []
    target = []
    moves = []
    moves.append(f'{source} {auxiliary} {target}')

    def move_disks(n, src, aux, dst):
        if n <= 0:
            return
        move_disks(n - 1, src, dst, aux)
        dst.append(src.pop())
        moves.append(f'{source} {auxiliary} {target}')
        move_disks(n - 1, aux, src, dst)
    
    move_disks(disks, source, auxiliary, target)    
    return '\n'.join(moves)
