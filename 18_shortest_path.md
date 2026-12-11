# Shortest Path

Given a simple, unweighted, undirected, connected graph and a starting vertex S, find
- The shortest dist from S to every other vertex
- The shortest path

```python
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
```

Start with a queue Q=\[s\]
and a list D=list of length V filled with infinity, with D\[s\] = 0
and another list P=list of length V filled with null

Process the next node in the queue. 
Find all the adjacent nodes with D = INF, add to queue,
set P\[adj\] = node
set D\[adj\] = D\[node\] + 1

### Time complexity
- Creating a list of length V takes θ(V) time, so before our loop it takes θ(V) time
- Our while loop runs V times, once for each vertex (this makes sense)
- θ(1) for the inside of the for loop 
- But our for loop is complicated

A) If we have an adjacency_matrix, we have
T(V, E) = θ(V^2), (for loop runs V times, finding adjacent nodes loops through V things)

B) If G is stored as a A.L. then this becomes tricky

First, ignoring the for loop, it takes: θ(V) + V * θ(1).

Now, let's calculate how many times it runs over the course of the entire algorithm.
We can see, that the for loop runs for every edge connected to a node. Every edge is connected to 2 nodes.
So, the for loop run 2 * E times!

T(V, E) = O(V + E)
