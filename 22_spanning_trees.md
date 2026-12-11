# Spanning Tree

A spanning tree is a subset of graph which has all the vertices and all the vertices are connected

A **minimum** spanning tree is the spanning tree where the sum of the weights of the edges is minimized

## Prim's Algorithm

A) Pick a any vertex S_0, then "grow a Tree"
B) Put S\_0 in S
C) While (S does not contain all vertices)
    D) Find minimum weight edge between an edge in S and not in S 
    E) Add the edge and the other vertex to S

F) S now contains all vertices, and the edges for a minimum spanning tree!

Time: θ(V^3) trivially, θ(E * lg V) with a min heap

## Kruskal's Algorithm 

A) Pick a min weight edge, if doesn't create a cycle, add the edge and the vertices to the graph
B) Do that V-1 times, (V-1 times gives E-1 edges and V vertices)

C) Time: The tricky part is cycle detection!
- If we use BFT/DFT for cycle detection we can get O((V - 1) * EV^2) = O(EV^3) (slow)
- If we use Union Find (disjoint set), time is O(E * α(V)) (where α is the inverse Ackerman function)
- The inverse Ackerman function grows so slow, that the time is essentially O(E) for any non-galatic dataset
