def shortest_path(adjacency_list: list[list[int]], s: int):
    v = len(adjacency_list)

    queue = [s]
    dist = [-1 for _ in range(v)]
    pred = [-1 for i in range(v)]

    dist[s] = 0

    while len(queue) != 0:
        node = queue.pop(0)

        for adj in adjacency_list[node]:
            if dist[adj] == -1:
                dist[adj] = dist[node] + 1
                pred[adj] = node
                queue.append(adj)

    print(dist)
    print(pred)

# 8 - 1, 6
# 1 - 8, 9
# 6 - 2, 5, 8
# 9 - 0, 1
# 2 - 6
# 5 - 6
# 0 - 3, 4, 7, 9
# 3 - 0
# 4 - 0
# 7 - 0
shortest_path([[3, 4, 7, 9], [8, 9], [6], [0], [0], [6], [2, 5, 8], [0], [1, 6], [0, 1]], 8)
