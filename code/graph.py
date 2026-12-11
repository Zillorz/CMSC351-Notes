# functions for generating graphs quickly
class Graph:
    @classmethod
    def from_edge_list(cls, edge_list: list[tuple[int, int]]) -> Graph:
        num_vertices = max([max(s, e) for (s, e) in edge_list]) + 1

        graph = Graph(num_vertices)

        for (s, e) in edge_list:
            graph.add_edge(s, e)

        return graph

    @classmethod
    def from_adj_list(cls, adj_list: list[list[int]]) -> Graph:
        num_vertices = sum(len(l) for l in adj_list) // 2

        graph = Graph(num_vertices)


        for (i, adj) in enumerate(adj_list):
            for a in adj:
                if not graph.edge(i, a):
                    graph.add_edge(i, a)

        return graph

    @classmethod
    def from_adj_matrix(cls, adj_matrix: list[list[int]]) -> Graph:
        num_vertices = sum(sum(l) for l in adj_matrix) // 2

        graph = Graph(num_vertices)

        for (i, ent) in enumerate(adj_matrix):
            for (j, item) in enumerate(ent):
                if item == 1 and not graph.edge(i, j):
                    graph.add_edge(i, j)

        return graph



    def __init__(self, num_vertices: int = 0, directed: bool = False):
        self.directed = directed
        self.edge_list = []
        self.num_vertices = num_vertices

    def new_vertex(self) -> int:
        vertex_id = self.num_vertices
        self.num_vertices += 1
        return vertex_id

    def add_edge(self, start: int, end: int):
        if start < 0 or start >= self.num_vertices:
            raise ValueError("start is out of bounds")
        elif end < 0 or end >= self.num_vertices:
            raise ValueError("end is out of bounds")

        self.edge_list.append((start, end))

    def edge(self, start: int, end: int):
        for (s, e) in self.edge_list:
            if (s == start and e == end) or (not self.directed and e == start and s == end):
                return True
        
        return False

    def adjacency_list(self):
        adj_list = [[] for _ in range(self.num_vertices)]

        for (s, e) in self.edge_list:
            adj_list[s].append(e)

            if not self.directed:
                adj_list[e].append(s)

        return [sorted(set(l)) for l in adj_list]

    def adjacency_matrix(self):
        adj_matr = [[0 for _ in range(self.num_vertices)] for _ in range(self.num_vertices)]

        for (s, e) in self.edge_list:
            adj_matr[s][e] = 1

            if not self.directed:
                adj_matr[e][s] = 1

        return adj_matr


g = Graph.from_edge_list([(0, 1), (1, 2), (2, 3), (3, 4), (4, 1)])
print(g.adjacency_matrix())
