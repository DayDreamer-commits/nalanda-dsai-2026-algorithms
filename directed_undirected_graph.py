"""Directed and Undirected Graph — Classroom Debugger Teaching Script.

How to present in class:
  1. Run with `F5` in VS Code / PyCharm, OR run `python3 directed_undirected_graph.py`.
  2. Execution STOPS at `breakpoint()` to compare Undirected vs Directed edges & BFS.
  3. Inspect `self.adj_list`, `self.adj_matrix`, `queue`, and `visited`.
  4. To run without stopping: `PYTHONBREAKPOINT=0 python3 directed_undirected_graph.py`
"""

from collections import deque


class Graph:
    """Represents either a Directed or Undirected graph using List + Matrix."""

    def __init__(self, vertices: list[str], directed: bool = False) -> None:
        self.vertices: list[str] = vertices
        # Flag controlling whether edges are one-way (True) or two-way (False).
        self.directed: bool = directed
        # Map vertex labels ("A", "B", ...) to row/column indices (0, 1, ...).
        self.index_map: dict[str, int] = {v: i for i, v in enumerate(vertices)}
        # Adjacency List: space O(V + E), fast for iterating neighbors.
        self.adj_list: dict[str, list[tuple[str, int]]] = {v: [] for v in vertices}
        # Adjacency Matrix: space O(V^2), O(1) edge lookup.
        n = len(vertices)
        self.adj_matrix: list[list[int]] = [[0] * n for _ in range(n)]

    def add_edge(self, u: str, v: str, weight: int = 1) -> None:
        """Add edge `u -> v`, and also `v -> u` if the graph is undirected."""
        i = self.index_map[u]
        j = self.index_map[v]

        # Record forward direction u -> v in both representations.
        self.adj_list[u].append((v, weight))
        self.adj_matrix[i][j] = weight

        if self.directed:
            # Directed graph: ONLY u -> v exists; v cannot travel back to u unless added.
            print(f"  [DIRECTED] Added one-way edge {u} -> {v} (w={weight})")
        else:
            # Undirected graph: mirror the edge so matrix[i][j] == matrix[j][i].
            self.adj_list[v].append((u, weight))
            self.adj_matrix[j][i] = weight
            print(f"  [UNDIRECTED] Added symmetric edge {u} <-> {v} (w={weight})")

    def print_degrees(self) -> None:
        """Show degree (undirected) vs in-degree / out-degree (directed)."""
        print("\n--- Vertex Degrees ---")
        for v in self.vertices:
            if not self.directed:
                # Undirected degree = total incident edges.
                deg = len(self.adj_list[v])
                print(f"  {v}: degree = {deg}")
            else:
                # Out-degree = outgoing edges from `v` (length of its adj_list).
                out_deg = len(self.adj_list[v])
                # In-degree = incoming edges to `v` (non-zero entries in column `v`).
                col = self.index_map[v]
                in_deg = sum(1 for row in self.adj_matrix if row[col] != 0)
                print(f"  {v}: in-degree = {in_deg}, out-degree = {out_deg}")

    def bfs(self, start: str) -> list[str]:
        """Breadth-First Search (level-by-level traversal) from `start`."""
        print(f"\n[BFS] Starting from '{start}' (directed={self.directed})")
        # Mark `start` visited immediately when enqueueing so it is never enqueued twice.
        visited: set[str] = {start}
        queue: deque[str] = deque([start])
        order: list[str] = []

        while queue:
            # Pop from the LEFT (FIFO) to visit closer nodes before farther ones.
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
        """Print both Adjacency List and Adjacency Matrix side by side."""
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
    # STOP HERE FOR CLASS: Inspect `ug.adj_matrix` (symmetric!) before running BFS from D.
    breakpoint()
    ug.bfs("D")

    print("\n=== PART 2: DIRECTED GRAPH ===")
    dg = Graph(nodes, directed=True)
    for u, v, w in edges:
        dg.add_edge(u, v, w)
    dg.print_representations()
    dg.print_degrees()
    # STOP HERE FOR CLASS: Inspect `dg.adj_matrix` (asymmetric!) and notice D has out-degree = 0.
    breakpoint()
    dg.bfs("D")
    dg.bfs("A")


if __name__ == "__main__":
    main()
