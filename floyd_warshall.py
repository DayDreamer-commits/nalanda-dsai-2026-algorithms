"""All-Pairs Shortest Path (APSP) & Floyd-Warshall Algorithm — Classroom Debugger Demo.

Computes shortest paths between EVERY pair of vertices (i, j) in O(V^3) time
by progressively allowing intermediate vertices k = 0, 1, ..., V-1.
"""

import math


def floyd_warshall(
    vertices: list[str],
    edges: list[tuple[str, str, int]],
) -> tuple[list[list[float]], list[list[int | None]], bool]:
    """Run Floyd-Warshall APSP and return (dist_matrix, next_hop_matrix, has_neg_cycle)."""
    n = len(vertices)
    idx = {v: i for i, v in enumerate(vertices)}

    # Step 1: Initialize distance matrix (0 on diagonal, inf elsewhere) and next_hop matrix.
    dist: list[list[float]] = [[math.inf] * n for _ in range(n)]
    next_hop: list[list[int | None]] = [[None] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0
        next_hop[i][i] = i

    for u, v, w in edges:
        i, j = idx[u], idx[v]
        dist[i][j] = w
        next_hop[i][j] = j

    print_matrix(vertices, dist, "Initial Distance Matrix (k = none)")

    # Step 2: Dynamic Programming — test each vertex k as an intermediate node.
    for k in range(n):
        k_name = vertices[k]
        print(f"\n[FLOYD-WARSHALL] Allowing intermediate vertex k = '{k_name}'")

        for i in range(n):
            for j in range(n):
                if dist[i][k] == math.inf or dist[k][j] == math.inf:
                    continue

                via_k = dist[i][k] + dist[k][j]
                if via_k < dist[i][j]:
                    old_val = dist[i][j]
                    dist[i][j] = via_k
                    next_hop[i][j] = next_hop[i][k]
                    print(f"  UPDATE {vertices[i]}->{vertices[j]} via {k_name}: {old_val} -> {via_k}")

        print_matrix(vertices, dist, f"Matrix after k = '{k_name}'")

    # Step 3: Check diagonal for negative-weight cycles (dist[i][i] < 0).
    has_neg_cycle = any(dist[i][i] < 0 for i in range(n))
    if has_neg_cycle:
        print("\n[ALERT] Negative-weight cycle detected on matrix diagonal!")
    else:
        print("\n[OK] No negative-weight cycles.")

    return dist, next_hop, has_neg_cycle


def reconstruct_path(vertices: list[str], next_hop: list[list[int | None]], u_idx: int, v_idx: int) -> list[str]:
    """Reconstruct shortest path between u_idx and v_idx from next_hop matrix."""
    if next_hop[u_idx][v_idx] is None:
        return []
    path = [vertices[u_idx]]
    curr = u_idx
    while curr != v_idx:
        curr = next_hop[curr][v_idx]  # type: ignore[assignment]
        path.append(vertices[curr])
    return path


def print_matrix(vertices: list[str], matrix: list[list[float]], title: str) -> None:
    """Pretty-print the V x V distance matrix."""
    print(f"\n--- {title} ---")
    header = "     " + " ".join(f"{v:>5}" for v in vertices)
    print(header)
    for i, v in enumerate(vertices):
        cells = []
        for val in matrix[i]:
            cells.append("  inf" if val == math.inf else f"{int(val):>5}")
        print(f"  {v}: " + " ".join(cells))


def main() -> None:
    vertices = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 3),
        ("A", "D", 7),
        ("B", "A", 8),
        ("B", "C", 2),
        ("C", "A", 5),
        ("C", "D", 1),
        ("D", "A", 2),
    ]

    dist, next_hop, neg_cycle = floyd_warshall(vertices, edges)
    if not neg_cycle:
        print("\n--- All-Pairs Shortest Paths ---")
        for i, u in enumerate(vertices):
            for j, v in enumerate(vertices):
                if i != j:
                    path = reconstruct_path(vertices, next_hop, i, j)
                    print(f"  {u} -> {v}: dist = {int(dist[i][j])}, path = {' -> '.join(path)}")


if __name__ == "__main__":
    main()
