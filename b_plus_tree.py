"""B+ Tree (Order 4) — Step-by-Step Classroom Debugger Demo.

Demonstrates leaf-level linked storage, leaf splitting (copying middle key up),
and internal node splitting (pushing middle key up).
"""


class BPlusNode:
    """Represents either a leaf node or an internal routing node in a B+ Tree."""

    def __init__(self, is_leaf: bool = False) -> None:
        self.is_leaf: bool = is_leaf
        # Sorted keys stored in this node.
        self.keys: list[int] = []
        # For internal nodes: child pointers. For leaf nodes: values (same length as keys).
        self.children: list = []
        # Linked-list pointer to the next leaf node for fast range scans.
        self.next: "BPlusNode | None" = None


class BPlusTree:
    """B+ Tree with configurable order (max children per internal node)."""

    def __init__(self, order: int = 4) -> None:
        # Maximum number of children an internal node can have.
        self.order: int = order
        # Maximum keys allowed in a node before it must split.
        self.max_keys: int = order - 1
        self.root: BPlusNode = BPlusNode(is_leaf=True)

    def search(self, key: int) -> str | None:
        """Navigate from root to leaf and return the stored value if found."""
        print(f"\n[SEARCH] key = {key}")
        current = self.root

        # Walk down internal nodes until reaching a leaf.
        while not current.is_leaf:
            print(f"  Internal node keys={current.keys}")
            idx = 0
            while idx < len(current.keys) and key >= current.keys[idx]:
                idx += 1
            print(f"  Follow child index {idx}")
            current = current.children[idx]

        # Scan the leaf node keys.
        print(f"  Reached leaf keys={current.keys}")
        for i, k in enumerate(current.keys):
            if k == key:
                val = current.children[i]
                print(f"  FOUND {key} -> {val}")
                return val
        print(f"  NOT FOUND: {key}")
        return None

    def insert(self, key: int, value: str) -> None:
        """Insert a key-value pair into the B+ Tree, splitting nodes if full."""
        print(f"\n[INSERT] key = {key}, value = {value}")
        promoted = self._insert_recursive(self.root, key, value)

        # If the root itself split, create a new root above it.
        if promoted is not None:
            promoted_key, right_child = promoted
            print(f"  [ROOT SPLIT] Creating new root with promoted key = {promoted_key}")
            new_root = BPlusNode(is_leaf=False)
            new_root.keys = [promoted_key]
            new_root.children = [self.root, right_child]
            self.root = new_root

    def _insert_recursive(self, node: BPlusNode, key: int, value: str) -> tuple[int, BPlusNode] | None:
        if node.is_leaf:
            # Find sorted insertion index in leaf.
            idx = 0
            while idx < len(node.keys) and node.keys[idx] < key:
                idx += 1
            if idx < len(node.keys) and node.keys[idx] == key:
                # Overwrite existing value if key already exists.
                node.children[idx] = value
                print(f"  Updated existing key {key} in leaf")
                return None

            node.keys.insert(idx, key)
            node.children.insert(idx, value)
            print(f"  Inserted ({key}) into leaf -> keys={node.keys}")

            # Split leaf if it exceeds max_keys.
            if len(node.keys) > self.max_keys:
                return self._split_leaf(node)
            return None

        # Internal node: find which child subtree to descend into.
        child_idx = 0
        while child_idx < len(node.keys) and key >= node.keys[child_idx]:
            child_idx += 1
        print(f"  Descend from internal {node.keys} -> child[{child_idx}]")

        promoted = self._insert_recursive(node.children[child_idx], key, value)
        if promoted is None:
            return None

        # Child split: insert promoted_key and right_child into this internal node.
        promoted_key, right_child = promoted
        node.keys.insert(child_idx, promoted_key)
        node.children.insert(child_idx + 1, right_child)
        print(f"  Internal node absorbed {promoted_key} -> keys={node.keys}")

        if len(node.keys) > self.max_keys:
            return self._split_internal(node)
        return None

    def _split_leaf(self, leaf: BPlusNode) -> tuple[int, BPlusNode]:
        """Split a full leaf and COPY the first key of the right leaf upward."""
        mid = len(leaf.keys) // 2
        right_leaf = BPlusNode(is_leaf=True)

        # Move second half of keys and values to right_leaf.
        right_leaf.keys = leaf.keys[mid:]
        right_leaf.children = leaf.children[mid:]
        leaf.keys = leaf.keys[:mid]
        leaf.children = leaf.children[:mid]

        # Maintain leaf linked list for range queries.
        right_leaf.next = leaf.next
        leaf.next = right_leaf

        # In a B+ Tree, the promoted key stays in the right leaf too!
        promoted_key = right_leaf.keys[0]
        print(f"  [SPLIT LEAF] left={leaf.keys}, right={right_leaf.keys}, copy up={promoted_key}")
        return promoted_key, right_leaf

    def _split_internal(self, node: BPlusNode) -> tuple[int, BPlusNode]:
        """Split a full internal node and PUSH the middle key upward."""
        mid = len(node.keys) // 2
        promoted_key = node.keys[mid]

        right_node = BPlusNode(is_leaf=False)
        right_node.keys = node.keys[mid + 1:]
        right_node.children = node.children[mid + 1:]

        node.keys = node.keys[:mid]
        node.children = node.children[:mid + 1]

        print(f"  [SPLIT INTERNAL] left={node.keys}, right={right_node.keys}, push up={promoted_key}")
        return promoted_key, right_node

    def print_tree(self) -> None:
        """Print B+ Tree level by level and show the leaf linked list."""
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

        # Traverse leaf linked list from leftmost leaf.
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
    keys = [10, 20, 5, 6, 12, 30, 7, 17, 25, 35]

    for k in keys:
        bpt.insert(k, f"val_{k}")
        bpt.print_tree()

    bpt.search(17)
    bpt.search(99)


if __name__ == "__main__":
    main()
