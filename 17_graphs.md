# Graphs

## Definition

A) A graph is a collection of vertices (nodes) and edges. An edge is a connection between two vertices.

B) Two vertices are adjacent if an edge connects them

C) The degree of a vertex is the number of "edge ends" (self loops count as 2) which meet at the vertex

D) A loop is an edge connecting a vertex to itself (NOT a circuit)

E) Multiple edges are when two vertices are connected by more than one edge

F) A graph is simple if it has no loops and no multiple edges
- Not universal definition
- Almost all of our graphs will be simple

G) A graph is weighted if the edges have assigned numerical values (distance, cost, etc..)
- We mostly focus on strictly positive weights

H) A graph is directed, if the edges have directions (one way)

I) Typically we use
- V or n = # of vertices
- E = # number of edges

J) Almost all gt algorithms have time complexity in terms of V *and* E
- to clarify: f(V, E) = O(V + E^2) means $\exists C > 0 E_0 V_0, \text{if} E \ge E_0 \text{AND} V \ge V_0 \text{then} f(V, E) < C(V + E^2)$
- Sometimes, edges and vertices have certain restrictions, which means the time complexity can be in terms of just one of them

Ex) Simple graphs

A simple graph can have at most V(V - 1)/2 edges (all vertices connected to all others)
so if f(V, E) = O(V + E) we can say f(V, E) = O(V + V(V - 1) / 2) = O(V^2)

### Connectivity definitions

A) defn: A walk in a (SUU: simple, undirected, unweighted) graph is a route between two vertices (can be the same).
   Allows repeated vertices and edges
B) defn: A trail is a walk without repeated edges
C) defn: A path is a trail without repeated vertices (or walk with no repeated edges or vertices)

D) defn: A cycle is a path which starts and ends at the same vertex (or a trail with only the first and last vertex being repeats)
E) defn: A graph is connected if there exists a path between the two vertices

## Storage of Graphs

A) Adjacency matrix

Represent a graph with V vertices as a V x V matrix, $(v_{i,j}) = \text{1 if i and j are adjacent, 0 otherwise}$

In an undirected graph, our matrix is symmetric (V = V^T)

B) Adjacency List

Represent a graph with V vertices as a list (AL) with V entries.

Each entry AL\[i\] = the list of vertices adjacent to i

Notes:
- An adjacency matrix can check if two nodes are adjacent in O(1), but takes O(V) to check the degree of a vertex
- An adjacency list needs to O(V) time to check if two nodes are adjacent, but can check degree in O(1). Also, the O(V) is usually better than the adjacency matrix, especially for sparse graphs.
