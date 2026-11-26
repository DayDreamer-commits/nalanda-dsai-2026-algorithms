"""Directed and Undirected Graph — Step-by-Step Classroom Debugger Demo.

Demonstrates how edges behave differently in an Undirected Graph (symmetric)
versus a Directed Graph (one-way), using both Adjacency List and Matrix.
"""

from collections import deque


class Graph:
    """Supports both directed and undirected weighted/unweighted graphs."""

    def __init__(self, vertices: list[str], directed: bool = False) -> None:
        self.vertices: list[str] = vertices
        self.directed: bool = directed
        # Map each vertex name to an integer index for matrix representation.
        self.index_map: dict[str, int] = {v: i for i, v in enumerate(vertices)}
        # Adjacency List: vertex -> list of (neighbor, weight).
        self.adj_list: dict[str, list[tuple[str, int]]] = {v: [] for v in vertices}
        # Adjacency Matrix: n x n grid initialized to 0 (no edge).
        n = len(vertices)
        self.adj_matrix: list[list[int]] = [[0] * n for _ in range(n)]

    def add_edge(self, u: str, v: str, weight: int = 1) -> None:
        """Add an edge u -> v (and v -> u if the graph is undirected)."""
        i = self.index_map[u]
        j = self.index_map[v]

        # Always add the forward edge u -> v.
        self.adj_list[u].append((v, weight))
        self.adj_matrix[i][j] = weight

        if self.directed:
            print(f"  [DIRECTED] Added one-way edge {u} -> {v} (w={weight})")
        else:
            # Undirected graph: mirror the edge v -> u.
            self.adj_list[v].append((u, weight))
            self.adj_matrix[j][i] = weight
            print(f"  [UNDIRECTED] Added symmetric edge {u} <-> {v} (w={weight})")

    def print_degrees(self) -> None:
        """Print degree (undirected) or in-degree / out-degree (directed)."""
        print("\n--- Vertex Degrees ---")
        for v in self.vertices:
            if not self.directed:
                deg = len(self.adj_list[v])
                print(f"  {v}: degree = {deg}")
            else:
                out_deg = len(self.adj_list[v])
                col = self.index_map[v]
                in_deg = sum(1 for row in self.adj_matrix if row[col] != 0)
                print(f"  {v}: in-degree = {in_deg}, out-degree = {out_deg}")

    def bfs(self, start: str) -> list[str]:
        """Run Breadth-First Search from `start`, printing every queue step."""
        print(f"\n[BFS] Starting from '{start}' (directed={self.directed})")
        visited: set[str] = {start}
        queue: deque[str] = deque([start])
        order: list[str] = []

        while queue:
            current = queue.popleft()
            order.append(current)
            print(f"  Visit '{current}' | queue={list(queue)}")

            for neighbor, _ in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    print(f"    Discover '{neighbor}' -> enqueue")

        print(f"  BFS Order: {' -> '.join(order)}")
        return order

    def print_representations(self) -> None:
        """Display both Adjacency List and Adjacency Matrix."""
        kind = "Directed" if self.directed else "Undirected"
        print(f"\n=== {kind} Graph Representations ===")
        print("Adjacency List:")
        for v in self.vertices:
            print(f"  {v}: {self.adj_list[v]}")
        print("Adjacency Matrix:")
        print("    " + "  ".join(self.vertices))
        for i, v in enumerate(self.vertices):
            row_str = "  ".join(str(x) for x in self.adj_matrix[i])
            print(f"  {v} [{row_str}]")


def main() -> None:
    nodes = ["A", "B", "C", "D"]
    edges = [("A", "B", 1), ("A", "C", 1), ("B", "D", 1), ("C", "D", 1)]

    print("=== PART 1: UNDIRECTED GRAPH ===")
    ug = Graph(nodes, directed=False)
    for u, v, w in edges:
        ug.add_edge(u, v, w)
    ug.print_representations()
    ug.print_degrees()
    ug.bfs("D")  # From D, undirected graph can reach A, B, C.

    print("\n=== PART 2: DIRECTED GRAPH ===")
    dg = Graph(nodes, directed=True)
    for u, v, w in edges:
        dg.add_edge(u, v, w)
    dg.print_representations()
    dg.print_degrees()
    dg.bfs("D")  # From D, directed graph has no outgoing edges!
    dg.bfs("A")


if __name__ == "__main__":
    main()
