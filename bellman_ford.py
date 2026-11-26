"""Single-Source Shortest Path (SSSP) & Bellman-Ford Algorithm — Classroom Debugger Script.

How to present in class:
  1. Run with `F5` in VS Code / PyCharm, OR run `python3 bellman_ford.py`.
  2. Execution STOPS at `breakpoint()` after each relaxation pass and on negative-cycle check.
  3. Watch `distances` converge across `|V| - 1` passes even with negative edge weights.
  4. To run without stopping: `PYTHONBREAKPOINT=0 python3 bellman_ford.py`
"""

import math


def bellman_ford(
    vertices: list[str],
    edges: list[tuple[str, str, int]],
    source: str,
) -> tuple[dict[str, float], dict[str, str | None], bool]:
    """Solve SSSP with negative weights in O(V * E) time and detect negative cycles."""
    print(f"\n[BELLMAN-FORD SSSP] Source = '{source}', |V| = {len(vertices)}, |E| = {len(edges)}")

    # Step 1: Initialize all distances to +infinity and source distance to 0.
    distances: dict[str, float] = {v: math.inf for v in vertices}
    previous: dict[str, str | None] = {v: None for v in vertices}
    distances[source] = 0

    num_vertices = len(vertices)

    # Step 2: Any simple shortest path has at most (|V| - 1) edges.
    # Therefore, relaxing EVERY edge (|V| - 1) times guarantees shortest paths converge.
    for iteration in range(1, num_vertices):
        print(f"\n  --- Pass {iteration} of {num_vertices - 1} ---")
        updated_any = False

        for u, v, weight in edges:
            # Cannot relax an edge starting from an unreachable vertex.
            if distances[u] == math.inf:
                continue

            candidate_dist = distances[u] + weight
            old_dist = distances[v]

            if candidate_dist < old_dist:
                # Shorter path found: update distance and predecessor.
                distances[v] = candidate_dist
                previous[v] = u
                updated_any = True
                print(f"    RELAX {u}->{v} (w={weight}): {old_dist} -> {candidate_dist}")

        print(f"    Distances after Pass {iteration}: {distances}")
        # STOP HERE FOR CLASS: Inspect `distances` and `previous` after Pass `iteration`.
        breakpoint()

        # Optimization: If no distance improved during a full pass, all paths are final.
        if not updated_any:
            print("    No updates in this pass; stopping early.")
            break

    # Step 3: Run 1 extra check pass (Pass |V|).
    # If ANY edge can still relax after |V| - 1 passes, a negative-weight cycle exists!
    has_negative_cycle = False
    for u, v, weight in edges:
        if distances[u] != math.inf and distances[u] + weight < distances[v]:
            has_negative_cycle = True
            print(f"\n  [ALERT] Negative-weight cycle detected via edge {u}->{v} (w={weight})!")
            # STOP HERE FOR CLASS: Show why `distances[u] + weight < distances[v]` proves a cycle.
            breakpoint()
            break

    if not has_negative_cycle:
        print("\n  [OK] No negative-weight cycle detected.")

    return distances, previous, has_negative_cycle


def reconstruct_path(previous: dict[str, str | None], source: str, target: str) -> list[str]:
    """Rebuild shortest path from `source` to `target` using `previous`."""
    path: list[str] = []
    current: str | None = target
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    if path and path[0] == source:
        return path
    return []


def main() -> None:
    vertices = ["S", "A", "B", "C", "D"]
    # Negative edge weights (B->A = -2, C->D = -1) work here, unlike Dijkstra.
    edges = [
        ("S", "A", 6),
        ("S", "B", 7),
        ("A", "C", 5),
        ("A", "D", -4),
        ("B", "A", -2),
        ("B", "C", 8),
        ("C", "D", -1),
        ("D", "S", 2),
    ]

    distances, previous, neg_cycle = bellman_ford(vertices, edges, "S")
    if not neg_cycle:
        print("\n--- Final SSSP Results from S ---")
        for v in vertices:
            path = reconstruct_path(previous, "S", v)
            print(f"  To {v}: dist = {distances[v]}, path = {' -> '.join(path)}")

    # Example 2: Demonstrate negative-weight cycle detection (A -> B -> C -> A has total weight -1).
    print("\n=== NEGATIVE CYCLE DEMO ===")
    cyc_vertices = ["A", "B", "C"]
    cyc_edges = [("A", "B", 1), ("B", "C", -3), ("C", "A", 1)]
    bellman_ford(cyc_vertices, cyc_edges, "A")


if __name__ == "__main__":
    main()
