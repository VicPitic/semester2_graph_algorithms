class Graph:

    # O(1)
    def __init__(self):
        self._matrix = []
        self._label_to_idx = {}
        self._idx_to_label = []
        self._edge_count = 0

    # O(V)
    def add_vertex(self, vertex):
        if vertex in self._label_to_idx:
            raise ValueError(f"Vertex '{vertex}' already exists in the graph.")

        idx = len(self._idx_to_label)
        self._label_to_idx[vertex] = idx
        self._idx_to_label.append(vertex)

        for row in self._matrix:
            row.append(False)

        self._matrix.append([False] * (idx + 1))

    # O(1)
    def add_edge(self, initial_vertex, terminal_vertex):
        if initial_vertex not in self._label_to_idx:
            raise ValueError(f"Vertex '{initial_vertex}' does not exist.")
        if terminal_vertex not in self._label_to_idx:
            raise ValueError(f"Vertex '{terminal_vertex}' does not exist.")
        if initial_vertex == terminal_vertex:
            raise ValueError("Self-loops are not allowed in a simple graph.")

        i = self._label_to_idx[initial_vertex]
        j = self._label_to_idx[terminal_vertex]

        if not self._matrix[i][j]:
            self._matrix[i][j] = True
            self._edge_count += 1

    # O(1)
    def remove_edge(self, initial_vertex, terminal_vertex):
        if initial_vertex not in self._label_to_idx or terminal_vertex not in self._label_to_idx:
            return
        i = self._label_to_idx[initial_vertex]
        j = self._label_to_idx[terminal_vertex]
        if self._matrix[i][j]:
            self._matrix[i][j] = False
            self._edge_count -= 1

    # O(V²)
    def remove_vertex(self, vertex):
        if vertex not in self._label_to_idx:
            raise ValueError(f"Vertex '{vertex}' does not exist.")

        idx = self._label_to_idx[vertex]
        n = len(self._idx_to_label)

        for j in range(n):
            if self._matrix[idx][j]:
                self._edge_count -= 1
        for i in range(n):
            if i != idx and self._matrix[i][idx]:
                self._edge_count -= 1

        del self._matrix[idx]
        for row in self._matrix:
            del row[idx]

        del self._idx_to_label[idx]
        self._label_to_idx.clear()
        for new_idx, label in enumerate(self._idx_to_label):
            self._label_to_idx[label] = new_idx

    # O(1)
    def get_v(self):
        return len(self._idx_to_label)

    # O(1)
    def get_e(self):
        return self._edge_count

    # O(1)
    def is_edge(self, initial_vertex, terminal_vertex):
        if initial_vertex not in self._label_to_idx:
            return False
        if terminal_vertex not in self._label_to_idx:
            return False
        i = self._label_to_idx[initial_vertex]
        j = self._label_to_idx[terminal_vertex]
        return self._matrix[i][j]

    # O(V)
    def neighbors(self, vertex):
        if vertex not in self._label_to_idx:
            raise ValueError(f"Vertex '{vertex}' does not exist.")
        i = self._label_to_idx[vertex]
        result = []
        for j in range(len(self._idx_to_label)):
            if self._matrix[i][j]:
                result.append(self._idx_to_label[j])
        return result

    # O(V)
    def inbound_neighbors(self, vertex):
        if vertex not in self._label_to_idx:
            raise ValueError(f"Vertex '{vertex}' does not exist.")
        j = self._label_to_idx[vertex]
        result = []
        for i in range(len(self._idx_to_label)):
            if self._matrix[i][j]:
                result.append(self._idx_to_label[i])
        return result

    # O(V)
    def get_vertices(self):
        return list(self._idx_to_label)

    # O(V²)
    def get_edges(self):
        edges = []
        n = len(self._idx_to_label)
        for i in range(n):
            for j in range(n):
                if self._matrix[i][j]:
                    edges.append((self._idx_to_label[i], self._idx_to_label[j]))
        return edges

    # O(V²)
    def __str__(self):
        lines = ["directed unweighted"]
        n = len(self._idx_to_label)

        has_edge = [False] * n

        for i in range(n):
            for j in range(n):
                if self._matrix[i][j]:
                    lines.append(f"{self._idx_to_label[i]} {self._idx_to_label[j]}")
                    has_edge[i] = True
                    has_edge[j] = True

        for i in range(n):
            if not has_edge[i]:
                lines.append(str(self._idx_to_label[i]))

        return "\n".join(lines)


if __name__ == "__main__":
    g = Graph()

    for v in [1, 2, 3, 4, 5, 7, 8]:
        g.add_vertex(v)

    g.add_edge(1, 2)
    g.add_edge(2, 1)
    g.add_edge(3, 4)
    g.add_edge(4, 5)
    g.add_edge(5, 2)

    print(g)
    print()

    print(f"Vertices count : {g.get_v()}")
    print(f"Edges count    : {g.get_e()}")
    print(f"is_edge(1, 2)  : {g.is_edge(1, 2)}")
    print(f"is_edge(2, 3)  : {g.is_edge(2, 3)}")
    print(f"neighbors(5)   : {g.neighbors(5)}")
    print(f"inbound(2)     : {g.inbound_neighbors(2)}")
    print(f"All vertices   : {g.get_vertices()}")
    print(f"All edges      : {g.get_edges()}")

    try:
        g.add_vertex(1)
    except ValueError as e:
        print(f"\nExpected error  : {e}")

    try:
        g.add_edge(1, 99)
    except ValueError as e:
        print(f"Expected error  : {e}")

    g.remove_vertex(7)
    g.remove_edge(1, 2)
    print(f"\nAfter removing vertex 7 and edge (1,2):")
    print(g)
