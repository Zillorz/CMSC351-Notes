Infinity = 10 ** 100

# adj[i][j] = infinity if no edge exists, weight of edge otherwise
def floyd(adj: list[list[int]]):
    V = len(adj)

    dist = [[Infinity] * V] * V
    pred: list[list[int | None]] = [[-1] * V] * V

    for i in range(0, V):
        for j in range(0, V):
            if i == j:
                dist[i][j] = 0
                pred[i][j] = None
            elif adj[i][j] != Infinity:
                dist[i][j] = adj[i][j]
                pred[i][j] = i


    for k in range(0, V):
        for i in range(0, V):
            for j in range(0, V):
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    pred[i][j] = pred[k][j]

    # Done!
