"""Dijkstra's Shortest Path Algorithm — Classroom Debugger Teaching Script.

How to present in class:
  1. Run with `F5` in VS Code / PyCharm, OR run `python3 dijkstra.py`.
  2. Execution STOPS at `breakpoint()` each time a vertex is settled or an edge relaxes.
  3. Watch `distances`, `previous`, `visited`, and `pq` in the debugger Variables pane.
  4. To run without stopping: `PYTHONBREAKPOINT=0 python3 dijkstra.py`
"""

import heapq
import math


def dijkstra(graph: dict[str, list[tuple[str, int]]], start: str) -> tuple[dict[str, float], dict[str, str | None]]:
    """Compute Single-Source Shortest Paths for non-negative edge weights."""
    print(f"\n[DIJKSTRA] Starting from source = '{start}'")

    # Step 1: Every node starts at infinity distance except the source (distance 0).
    distances: dict[str, float] = {node: math.inf for node in graph}
    previous: dict[str, str | None] = {node: None for node in graph}
    distances[start] = 0

    # `visited` stores vertices whose shortest distance is permanently finalized ("settled").
    visited: set[str] = set()

    # Min-heap priority queue storing `(distance, vertex_name)` tuples.
    # Python's heapq always pops the tuple with the smallest `distance` first.
    pq: list[tuple[float, str]] = [(0, start)]

    step = 1
    while pq:
        # Step 2: Greedy choice — pop the unsettled vertex with the minimum known distance.
        current_dist, current_node = heapq.heappop(pq)

        # Because we push duplicate entries instead of decrease-key, skip stale entries.
        if current_node in visited:
            print(f"  Skip stale heap entry ({current_dist}, '{current_node}')")
            continue

        # Mark `current_node` as settled: its shortest path from `start` is now final!
        visited.add(current_node)
        print(f"\n  Step {step}: Settled '{current_node}' with dist = {current_dist}")
        # STOP HERE FOR CLASS: Inspect `current_node`, `current_dist`, `visited`, and `pq`.
        breakpoint()
        step += 1

        # Step 3: Edge Relaxation — check if going through `current_node` improves any neighbor.
        for neighbor, weight in graph[current_node]:
            # Settled vertices already have their optimal distance; skip them.
            if neighbor in visited:
                continue

            # Compute candidate distance: (best distance to current_node) + (edge weight).
            candidate_dist = current_dist + weight
            old_dist = distances[neighbor]

            if candidate_dist < old_dist:
                # Found a shorter route! Update `distances`, `previous`, and push to heap.
                distances[neighbor] = candidate_dist
                previous[neighbor] = current_node
                heapq.heappush(pq, (candidate_dist, neighbor))
                print(f"    RELAX edge {current_node}->{neighbor} (w={weight}): {old_dist} -> {candidate_dist}")
            else:
                print(f"    NO RELAX {current_node}->{neighbor} (w={weight}): {candidate_dist} >= {old_dist}")

        print(f"    Distances now: {distances}")

    return distances, previous


def reconstruct_path(previous: dict[str, str | None], start: str, target: str) -> list[str]:
    """Walk backward from `target` to `start` using `previous` pointers, then reverse."""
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
    # Weighted directed graph (all edge weights >= 0, required by Dijkstra).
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
