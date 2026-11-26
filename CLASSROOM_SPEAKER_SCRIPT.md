# Classroom Debugger Speaker Script (Nalanda DSAI 2026)

Use this guide while stepping through each Python script with `F5` (IDE) or `python3 <file>.py` (`pdb`).
Type `c` in `pdb` (or click **Continue** in your IDE) to jump to the next `breakpoint()`.
To run a script straight through without stopping: `PYTHONBREAKPOINT=0 python3 <file>.py`.

---

## 1. Binary Search Tree (`bst.py`)
1. **Breakpoint 1 (`insert` on empty tree):**
   * *Say:* "Notice `self.root` was `None`. Every BST begins by pointing `root` to the first allocated node (`50`)."
2. **Breakpoint 2 (`search` found):**
   * *Say:* "Look at `step` and `current.key`: we never scanned the whole tree. Each comparison discarded half the remaining subtree."
3. **Breakpoint 3 (`_delete_recursive` target found):**
   * *Say:* "Inspect `node.left` and `node.right`. If one is `None`, we bypass the node. If both exist (like root `50`), we find the smallest key in the right subtree (`successor = 60`), copy it up, and delete the duplicate leaf."

---

## 2. AVL Tree (`avl_tree.py`)
1. **Breakpoint in `rotate_left` / `rotate_right` (BEFORE):**
   * *Watch:* `z.key`, `y.key`, `moving_subtree`, and the `BEFORE` ASCII subtree.
   * *Say:* "Node `z` has balance factor `+2` or `-2`. Node `y` is rising to replace `z`. Look at `moving_subtree` (`t2` or `t3`): it detaches from `y` and attaches to `z` so BST order stays intact."
2. **Breakpoint in `rotate_left` / `rotate_right` (AFTER):**
   * *Watch:* `AFTER` ASCII subtree, `y.height`, `z.height`.
   * *Say:* "Notice we updated `z`'s height before `y`'s height because `z` is now a child of `y`. Every balance factor is back in `{-1, 0, +1}`."
3. **Breakpoint in `_insert_recursive` (`LR` / `RL` Double Rotation):**
   * *Say:* "A single rotation cannot fix a zig-zag (`LR` or `RL`). We first rotate the child to straighten it into a line, then rotate the parent."

---

## 3. Red-Black Tree (`red_black_tree.py`)
1. **Breakpoint in `_fix_insert` (Red-Red Violation):**
   * *Watch:* `k.key`, `k.parent.key`, `uncle.key`, `uncle.color`, `grandparent.key`.
   * *Say:* "Both `k` and `k.parent` are RED! Look at `uncle.color`: if `RED`, we only recolor (Case 1). If `BLACK`, we rotate—first straightening a Triangle (Case 2), then rotating the Line (Case 3)."
2. **Breakpoints in `left_rotate` / `right_rotate` (BEFORE & AFTER):**
   * *Say:* "Unlike AVL, Red-Black nodes also track `.parent` pointers. Watch `moving_subtree` transfer and both parent links update."

---

## 4. B+ Tree (`b_plus_tree.py`)
1. **Breakpoint in `_split_leaf`:**
   * *Watch:* `leaf.keys` (4 keys when `max_keys = 3`).
   * *Say:* "This leaf overflowed! In a B+ Tree, we split the leaf in half, link `leaf.next -> right_leaf` for range scans, and **COPY** `right_leaf.keys[0]` up to the parent—keeping the data in the leaf."
2. **Breakpoint in `_split_internal`:**
   * *Watch:* `node.keys` and `node.children`.
   * *Say:* "This internal index node overflowed! Unlike a leaf split, we **PUSH** the middle key upward and remove it from this node."

---

## 5. Directed & Undirected Graph (`directed_undirected_graph.py`)
1. **Breakpoint 1 (Undirected Graph `ug`):**
   * *Watch:* `ug.adj_matrix`.
   * *Say:* "Notice `ug.adj_matrix` is symmetric across the main diagonal. Calling `bfs('D')` reaches every node because edges work both ways."
2. **Breakpoint 2 (Directed Graph `dg`):**
   * *Watch:* `dg.adj_matrix` and `D`'s `out-degree = 0`.
   * *Say:* "In the directed graph, the matrix is asymmetric. Starting `bfs('D')` stops immediately at `D` because all edges point inward, not outward."

---

## 6. Dijkstra's Algorithm (`dijkstra.py`)
1. **Breakpoint in `dijkstra` (Vertex Settled):**
   * *Watch:* `current_node`, `current_dist`, `visited`, `distances`, and `pq`.
   * *Say:* "The min-heap popped `current_node` with the smallest tentative distance. Because all edge weights are non-negative, `current_dist` is now permanently optimal. Next, we relax its outgoing edges."

---

## 7. SSSP & Bellman-Ford (`bellman_ford.py`)
1. **Breakpoint after each Pass (`iteration`):**
   * *Watch:* `distances` and `previous`.
   * *Say:* "After Pass `k`, every shortest path using at most `k` edges is guaranteed accurate—even with negative edge weights. Notice how negative edges (`B->A = -2`, `C->D = -1`) pull distances down."
2. **Breakpoint on Pass `|V|` (Negative Cycle):**
   * *Say:* "We already ran `|V| - 1` passes. Because an edge still relaxed on Pass `|V|`, a negative-weight cycle exists!"

---

## 8. APSP & Floyd-Warshall (`floyd_warshall.py`)
1. **Breakpoint after each intermediate `k`:**
   * *Watch:* `dist` matrix and `next_hop` matrix.
   * *Say:* "We just tested allowing vertex `k` as a layover between every pair `(i, j)`. Any cell that shrank updated `dist[i][j] = dist[i][k] + dist[k][j]`. Check the diagonal at the end: any negative entry means a negative cycle."
