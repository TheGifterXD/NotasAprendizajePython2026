def dfs(adj_matrix, node_tag):
    visited = {node_tag}
    stack = [node_tag]
    order = []

    while stack:
        node = stack.pop()
        order.append(node)
        
        for neighbor in range(len(adj_matrix) - 1, -1, -1):
            if neighbor not in visited and adj_matrix[node][neighbor] == 1:
                visited.add(neighbor)
                stack.append(neighbor)
    
    return order
