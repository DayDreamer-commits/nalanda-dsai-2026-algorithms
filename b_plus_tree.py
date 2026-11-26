"""B+ Tree (Order 4) — Classroom Debugger Teaching Script.

How to present in class:
  1. Run with `F5` in VS Code / PyCharm, OR run `python3 b_plus_tree.py`.
  2. Execution STOPS at `breakpoint()` right before every Leaf Split and Internal Split.
  3. Contrast Leaf Split (COPY middle key up) vs Internal Split (PUSH middle key up).
  4. To run without stopping: `PYTHONBREAKPOINT=0 python3 b_plus_tree.py`
"""


class BPlusNode:
    """Represents either a leaf node (data) or an internal routing node (index)."""

    def __init__(self, is_leaf: bool = False) -> None:
        # True for bottom-level data leaves; False for upper-level routing nodes.
        self.is_leaf: bool = is_leaf
        # Sorted list of separator/record keys.
        self.keys: list[int] = []
        # Internal nodes store child BPlusNode pointers; Leaf nodes store record values.
        self.children: list = []
        # Singly-linked list pointer connecting all leaves left-to-right for fast range scans.
        self.next: "BPlusNode | None" = None


class BPlusTree:
    """B+ Tree of order `m` (each node holds at most `m - 1` keys)."""

    def __init__(self, order: int = 4) -> None:
        # Order = max children per internal node (here 4 -> max 3 keys per node).
        self.order: int = order
        self.max_keys: int = order - 1
        # Start with a single empty leaf as the root.
        self.root: BPlusNode = BPlusNode(is_leaf=True)

    def search(self, key: int) -> str | None:
        """Navigate from root to the target leaf and scan its keys."""
        print(f"\n[SEARCH] key = {key}")
        current = self.root

        # Phase 1: Descend through internal index nodes (no data values live here).
        while not current.is_leaf:
            print(f"  Internal node keys={current.keys}")
            idx = 0
            # Advance while `key >= separator`: B+ Tree sends equal keys to the RIGHT child!
            while idx < len(current.keys) and key >= current.keys[idx]:
                idx += 1
            print(f"  Follow child index {idx}")
            current = current.children[idx]

        # Phase 2: Linear/binary scan inside the leaf node.
        print(f"  Reached leaf keys={current.keys}")
        for i, k in enumerate(current.keys):
            if k == key:
                val = current.children[i]
                print(f"  FOUND {key} -> {val}")
                return val
        print(f"  NOT FOUND: {key}")
        return None

    def insert(self, key: int, value: str) -> None:
        """Insert `(key, value)` and grow the tree upward if the root splits."""
        print(f"\n[INSERT] key = {key}, value = {value}")
        promoted = self._insert_recursive(self.root, key, value)

        # If the root split, `promoted` contains `(promoted_key, right_child)`.
        if promoted is not None:
            promoted_key, right_child = promoted
            print(f"  [ROOT SPLIT] Creating new root with promoted key = {promoted_key}")
            new_root = BPlusNode(is_leaf=False)
            new_root.keys = [promoted_key]
            # Old root becomes left child; newly split node becomes right child.
            new_root.children = [self.root, right_child]
            self.root = new_root

    def _insert_recursive(self, node: BPlusNode, key: int, value: str) -> tuple[int, BPlusNode] | None:
        # Base Case: We reached a leaf node where all actual data lives.
        if node.is_leaf:
            idx = 0
            while idx < len(node.keys) and node.keys[idx] < key:
                idx += 1
            # Update in-place if key already exists.
            if idx < len(node.keys) and node.keys[idx] == key:
                node.children[idx] = value
                print(f"  Updated existing key {key} in leaf")
                return None

            # Insert key and value at the sorted position.
            node.keys.insert(idx, key)
            node.children.insert(idx, value)
            print(f"  Inserted ({key}) into leaf -> keys={node.keys}")

            # Check if this leaf overflowed (`len > max_keys`).
            if len(node.keys) > self.max_keys:
                return self._split_leaf(node)
            return None

        # Recursive Case: Internal node — route to the correct child subtree.
        child_idx = 0
        while child_idx < len(node.keys) and key >= node.keys[child_idx]:
            child_idx += 1
        print(f"  Descend from internal {node.keys} -> child[{child_idx}]")

        promoted = self._insert_recursive(node.children[child_idx], key, value)
        if promoted is None:
            return None

        # Child split! Insert the promoted separator key and new right child pointer here.
        promoted_key, right_child = promoted
        node.keys.insert(child_idx, promoted_key)
        node.children.insert(child_idx + 1, right_child)
        print(f"  Internal node absorbed {promoted_key} -> keys={node.keys}")

        # Check if this internal node also overflowed.
        if len(node.keys) > self.max_keys:
            return self._split_internal(node)
        return None

    def _split_leaf(self, leaf: BPlusNode) -> tuple[int, BPlusNode]:
        """Split an overflowed leaf and COPY the split key upward."""
        # STOP HERE FOR CLASS: Inspect `leaf.keys` (4 keys when max_keys=3) before splitting!
        breakpoint()
        mid = len(leaf.keys) // 2
        right_leaf = BPlusNode(is_leaf=True)

        # Move upper half of keys/values into `right_leaf`.
        right_leaf.keys = leaf.keys[mid:]
        right_leaf.children = leaf.children[mid:]
        leaf.keys = leaf.keys[:mid]
        leaf.children = leaf.children[:mid]

        # Splice `right_leaf` into the leaf linked list right after `leaf`.
        right_leaf.next = leaf.next
        leaf.next = right_leaf

        # Crucial B+ Tree rule: COPY `right_leaf.keys[0]` up (it stays in the leaf too!).
        promoted_key = right_leaf.keys[0]
        print(f"  [SPLIT LEAF] left={leaf.keys}, right={right_leaf.keys}, copy up={promoted_key}")
        return promoted_key, right_leaf

    def _split_internal(self, node: BPlusNode) -> tuple[int, BPlusNode]:
        """Split an overflowed internal node and PUSH the middle key upward."""
        # STOP HERE FOR CLASS: Inspect `node.keys` and `node.children` before internal split!
        breakpoint()
        mid = len(node.keys) // 2
        # Unlike leaf splits, internal nodes PUSH `node.keys[mid]` up (do NOT keep a copy).
        promoted_key = node.keys[mid]

        right_node = BPlusNode(is_leaf=False)
        right_node.keys = node.keys[mid + 1:]
        right_node.children = node.children[mid + 1:]

        node.keys = node.keys[:mid]
        node.children = node.children[:mid + 1]

        print(f"  [SPLIT INTERNAL] left={node.keys}, right={right_node.keys}, push up={promoted_key}")
        return promoted_key, right_node

    def print_tree(self) -> None:
        """Print B+ Tree levels and the bottom-level leaf linked list."""
        print("\n--- Current B+ Tree ---")
        level = [self.root]
        depth = 0
        while level:
            labels = [f"{'L' if n.is_leaf else 'I'}{n.keys}" for n in level]
            print(f"  Level {depth}: " + "  |  ".join(labels))
            if level[0].is_leaf:
                break
            next_level = []
            for n in level:
                next_level.extend(n.children)
            level = next_level
            depth += 1

        # Walk the leaf chain from leftmost leaf using `.next`.
        leaf = self.root
        while not leaf.is_leaf:
            leaf = leaf.children[0]
        chain = []
        while leaf is not None:
            chain.append(str(leaf.keys))
            leaf = leaf.next
        print("  Leaf Chain: " + " -> ".join(chain))


def main() -> None:
    bpt = BPlusTree(order=4)
    # Sequence triggers multiple leaf splits and an internal node split.
    keys = [10, 20, 5, 6, 12, 30, 7, 17, 25, 35]

    for k in keys:
        bpt.insert(k, f"val_{k}")
        bpt.print_tree()

    bpt.search(17)
    bpt.search(99)


if __name__ == "__main__":
    main()
