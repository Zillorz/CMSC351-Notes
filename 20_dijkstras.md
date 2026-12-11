# Dijkstra's Algorithm

```python
todo()
```

Given a simple, connected, weighted, undirected graph and a starting vertex, find the distance/cost and shortest path to all other vertices

Steps:
1. Make array D = \[inf\] * V, P = \[None\] * V and priority queue Q
2. Add starting vertex S with priority 0 (lower is higher) to Q, set D\[S\] = 0
3. Loop until Q is empty
4. pop Q getting V, check all adjacent edges (U)
5. if D\[V\] + W(V, U) < D\[U\], set D\[U\] = D\[V\] + W(V, U), P\[U\] = V and add U to priority queue with priority dist\[U\]
6. Repeat until loop ends

Time)
A) if G is an AM, T(V, E) = θ(V) + V\[θ(V) + V * θ(1) + θ(1)\] = θ(V^2)

B) if G is an AL, 

First, we ask, over the entire algorithm, how many times does the entire for loop run?
We can see, it runs 2E times
So T(V, E) = θ(V^2 + E)

but 0 <= E <= V(V - 1) / 2, so T(V, E) = θ(V^2)
