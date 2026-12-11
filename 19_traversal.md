# Graph Traversal

## Breath-first traversal

```python
def dfs(adjacency_list: list[list[int]], s: int):
    v = len(adjacency_list)

    queue = [s]
    visited = [False for _ in range(v)]
    order = [s]
    visited[s] = True

    while len(queue) != 0:
        node = queue.pop(0)

        for adj in adjacency_list[node]:
            if not visited[adj]:
                queue.append(adj)
                visited[adj] = True
                order.append(adj)
                # visit(adj)
```

Idea: Given a SUUC graph and starting vertex s, visit every vertex

A) Idea - starting at S

Visit S (0 away), then all vertices 1 edge away, then 2, then 3...

### Impl

Shortest path algorithm, but modified. 
Instead of having a distance list, just have a visited list.
Instead of prev list, just push element to an order list.

### Time
- if G is stored with an AM: T(V, E) = θ(V^2)
- if G is stored with an AL: T(V, E) = θ(V + E) 

## Depth-first traversal

Idea: Whenever possible, follow to the next unvisited vertex when possible, if not, back up.

Pseudocode (This implementation uses an implicit stack through recursion):
```
--> WRONG?

func dfs(graph, node, visited, order):
    visited[node] = true
    order.push(node)

    for edge in graph.edges(node):
        if !visited[edge]:
            dfs(graph, edge, visited, order)

now, we call dfs with

let order = [];
dfs(graph, start, [false] * graph.vertices, order)
```

### Idea
- start /w a stack \[s\] and visited array
- pop the first stack element, push the adjacent vertices
- repeat
- BUT, this can add values to the stack multiple times!

Fixes
- if an elt is on the stack, don't push it again (StackSet?)
- When you pop an element, check if it's already been visited
- remove the earlier occurence and push it
