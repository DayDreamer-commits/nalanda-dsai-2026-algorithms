"""Single-Source Shortest Path (SSSP) & Bellman-Ford Algorithm — Classroom Debugger Demo.

Unlike Dijkstra's algorithm, Bellman-Ford handles NEGATIVE edge weights
and detects negative-weight cycles by running V-1 relaxation passes plus 1 check pass.
"""

import math


def bellman_ford(
    vertices: list[str],
    edges: list[tuple[str, str, int]],
    source: str,
) -> tuple[dict[str, float], dict[str, str | None], bool]:
    """Compute SSSP from `source` and report if a negative cycle exists."""
    print(f"\n[BELLMAN-FORD SSSP] Source = '{source}', |V| = {len(vertices)}, |E| = {len(edges)}")

    # Step 1: Initialize all distances to infinity, except source = 0.
    distances: dict[str, float] = {v: math.inf for v in vertices}
    previous: dict[str, str | None] = {v: None for v in vertices}
    distances[source] = 0

    num_vertices = len(vertices)

    # Step 2: Relax all edges (|V| - 1) times.
    for iteration in range(1, num_vertices):
        print(f"\n  --- Pass {iteration} of {num_vertices - 1} ---")
        updated_any = False

        for u, v, weight in edges:
            # Only relax if u is already reachable from source.
            if distances[u] == math.inf:
                continue

            candidate_dist = distances[u] + weight
            old_dist = distances[v]

            if candidate_dist < old_dist:
                distances[v] = candidate_dist
                previous[v] = u
                updated_any = True
                print(f"    RELAX {u}->{v} (w={weight}): {old_dist} -> {candidate_dist}")

        print(f"    Distances after Pass {iteration}: {distances}")
        if not updated_any:
            print("    No updates in this pass; stopping early.")
            break

    # Step 3: Run one extra pass (Pass |V|) to detect negative-weight cycles.
    has_negative_cycle = False
    for u, v, weight in edges:
        if distances[u] != math.inf and distances[u] + weight < distances[v]:
            has_negative_cycle = True
            print(f"\n  [ALERT] Negative-weight cycle detected via edge {u}->{v} (w={weight})!")
            break

    if not has_negative_cycle:
        print("\n  [OK] No negative-weight cycle detected.")

    return distances, previous, has_negative_cycle


def reconstruct_path(previous: dict[str, str | None], source: str, target: str) -> list[str]:
    """Trace shortest path from `source` to `target` using predecessor pointers."""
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
    # Includes negative edge weights (B->A = -2, C->D = -1), but no negative cycle.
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

    # Example 2: Graph with a negative-weight cycle (A -> B -> C -> A = -1).
    print("\n=== NEGATIVE CYCLE DEMO ===")
    cyc_vertices = ["A", "B", "C"]
    cyc_edges = [("A", "B", 1), ("B", "C", -3), ("C", "A", 1)]
    bellman_ford(cyc_vertices, cyc_edges, "A")


if __name__ == "__main__":
    main()
