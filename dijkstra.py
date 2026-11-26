"""Dijkstra's Shortest Path Algorithm — Step-by-Step Classroom Debugger Demo.

Set a breakpoint inside `dijkstra()` to watch `distances`, `previous`,
`visited`, and the priority queue `pq` update on every edge relaxation.
"""

import heapq
import math


def dijkstra(graph: dict[str, list[tuple[str, int]]], start: str) -> tuple[dict[str, float], dict[str, str | None]]:
    """Compute shortest distances from `start` to all reachable vertices."""
    print(f"\n[DIJKSTRA] Starting from source = '{start}'")

    # Step 1: Initialize all distances to infinity and predecessors to None.
    distances: dict[str, float] = {node: math.inf for node in graph}
    previous: dict[str, str | None] = {node: None for node in graph}
    distances[start] = 0

    # Track settled vertices whose shortest path is final.
    visited: set[str] = set()

    # Min-heap priority queue storing (distance, vertex).
    pq: list[tuple[float, str]] = [(0, start)]

    step = 1
    while pq:
        # Step 2: Pop the unsettled vertex with the smallest known distance.
        current_dist, current_node = heapq.heappop(pq)

        # Skip stale heap entries for already-settled vertices.
        if current_node in visited:
            print(f"  Skip stale heap entry ({current_dist}, '{current_node}')")
            continue

        visited.add(current_node)
        print(f"\n  Step {step}: Settled '{current_node}' with dist = {current_dist}")
        step += 1

        # Step 3: Relax all outgoing edges from current_node.
        for neighbor, weight in graph[current_node]:
            if neighbor in visited:
                continue

            candidate_dist = current_dist + weight
            old_dist = distances[neighbor]

            if candidate_dist < old_dist:
                # Found a shorter path to neighbor: update distance and predecessor.
                distances[neighbor] = candidate_dist
                previous[neighbor] = current_node
                heapq.heappush(pq, (candidate_dist, neighbor))
                print(f"    RELAX edge {current_node}->{neighbor} (w={weight}): {old_dist} -> {candidate_dist}")
            else:
                print(f"    NO RELAX {current_node}->{neighbor} (w={weight}): {candidate_dist} >= {old_dist}")

        print(f"    Distances now: {distances}")

    return distances, previous


def reconstruct_path(previous: dict[str, str | None], start: str, target: str) -> list[str]:
    """Rebuild the shortest path from `start` to `target` using predecessors."""
    path: list[str] = []
    current: str | None = target

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    if path and path[0] == start:
        return path
    return []


def main() -> None:
    # Weighted directed graph (adjacency list).
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 5), ("D", 10)],
        "C": [("E", 3)],
        "D": [("F", 11)],
        "E": [("D", 4)],
        "F": [],
    }

    distances, previous = dijkstra(graph, "A")

    print("\n--- Final Shortest Paths from A ---")
    for target in graph:
        path = reconstruct_path(previous, "A", target)
        print(f"  To {target}: dist = {distances[target]}, path = {' -> '.join(path)}")


if __name__ == "__main__":
    main()
