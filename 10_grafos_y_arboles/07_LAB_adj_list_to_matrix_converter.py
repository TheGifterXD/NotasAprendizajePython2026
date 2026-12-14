def adjacency_list_to_matrix(adj_list):
    n = len(adj_list)
    outer = [[0] * n for row_idx in range(n)]

    for node, neighbors in adj_list.items():
        for neighbor in neighbors:
            outer[node][neighbor] = 1

    for row in outer:
        print(row)

    return outer
