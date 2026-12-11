# Exam 3 Review

### Counting Sort
- time: θ(n + k)
- space: θ(n + k)
- stable: yes
- in-place: no
- understand pseudocode - don't memorize!

### Radix sort
- sorts items all w same digits/letters
- stable sort by least sig, then next
- typically counting sort, but doesn't have to be
- time (w counting sort): θ(d(n + k))
- stable: yes
- in-place: same as underlying sort
- trace sorting
- given a trace of the sorting procedure, figure out some missing digits or missing \#s

### Karatsuba
- Reduce number of SDM's
- time: T(n) = 3T(n/2) + θ(n)
- Draw Karatsuba tree
    - do a few
    - both # are split same # digits from the *right* side
    - how many: floor(# digits / 2)
    - stop when either is a single digit
    - a multiplication by 10 (the base) is a shift

## Graph
- edges, vertices, loops, mult, edges, weights, directed graphs, adj mat, adj list

### SPA
- What types of graphs? (undirected, unweighted)
- finds all shortests paths from a starting vertex
- our implementation needs a queue
- produces PRED + DIST
- time:
    - AM: θ(V^2)
    - AL: θ(V + E)
- Know pseudocode
- Know basic functioning even w/out the pseudocode

### BFT
- What type of graphs?
- What does it do? Visits closest vertices first
- High-level w/out pseudocode
- Know our queue pseudocode
- time - same as SPA

### DFT
- first 3 bullet points of BFT
- approach - simple stack version
- approach - ll/fs version
- time: LLFS: same as SPA, ss: not in exam

### Dijkstra's
- what type of graphs
- finds all shortests paths
- produces PRED + DIST
- trace some examples, what do things look like?
- what if the algorithm stops midway through? What does pred and dist look like?
- time: AM: θ(V^2), AL: θ(V^2 + E) which is θ(V^2)

### Floyd
- what type of graphs?
- Finds ALL shortest paths, no starting vertex.
- Dynamic: Pass-by-0
- Know matrices from graph by inspection
- w/out graph how to go from say PB 1 to PB 2.
- Time: θ(V^3)
- Interpret the matrices


