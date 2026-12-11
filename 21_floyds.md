# Floyd's algorithm

Finds all the shortest paths in a simple, connected, directed, weighted graph (including NEGATIVE weights)

```python
def floyd(adj: list[list[int]]):
    V = len(adj)

    dist = [[Infinity] * V] * V
    pred: list[list[int | None]] = [[None] * V] * V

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
```

### Idea
1. Start w/ two matrices (adjacency and weight)

A) distance matrix
D\[i, j\] = weight of edge i->j (if edge exists), 0 (if i = j), infinity otherwise

P\[i, j\] = i if (edge i->j exists or i = j), N otherwise

Interpretation
D\[i, j\] = shortest distance from i to j not allowing any intermediate vertices
P\[i ,j\] = if ∃ a shortest dist, then this is the pred of j on that path i to j

Iterate. Pass-by-0 step: Now we allow 0 as a intermediate vertex

for each i, j in the matrix we ask
Q: is D\[i + 0\] + D\[0, j\] < D\[i, j\]

if yes: D\[i, j\] = D\[i, 0\] + D\[0, j\], P\[I, J\] = P\[0, J\] 

Now our distance matrix has the shortest distance and pred for the graph with our start, end, and 0.

Repeat this process for all other vertices

Time complexity: Θ(V^3)
Space complexity: Θ(V^2)
