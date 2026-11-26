"""Binary Search Tree (BST) — Classroom Debugger Teaching Script.

How to present in class:
  1. Run with `F5` in VS Code / PyCharm, OR run `python3 bst.py` in terminal.
  2. Execution automatically STOPS at each `breakpoint()` line.
  3. Inspect `current.key`, `parent.key`, and `self.root` in the Variables pane.
  4. To run without stopping (for quick testing): `PYTHONBREAKPOINT=0 python3 bst.py`
"""


class BSTNode:
    """Represents a single node in the Binary Search Tree."""

    def __init__(self, key: int) -> None:
        # The integer value stored in this node; all ordering comparisons use this key.
        self.key: int = key
        # Reference to the left child subtree (every key inside left MUST be < self.key).
        self.left: "BSTNode | None" = None
        # Reference to the right child subtree (every key inside right MUST be > self.key).
        self.right: "BSTNode | None" = None


class BinarySearchTree:
    """Manages BST insert, search, delete, and ASCII tree visualization."""

    def __init__(self) -> None:
        # Initially the tree has no nodes, so root points to None.
        self.root: BSTNode | None = None

    def insert(self, key: int) -> None:
        """Insert a key into the BST while maintaining the BST ordering invariant."""
        print(f"\n[INSERT] Starting insertion of key = {key}")
        # Allocate the new node in memory before we search for its home.
        new_node = BSTNode(key)

        # Base Case: If the tree is empty, this new node becomes the root.
        if self.root is None:
            self.root = new_node
            print(f"  Tree was empty. Set root = {key}")
            # STOP HERE FOR CLASS: Show students that `self.root` now points to `new_node`.
            breakpoint()
            return

        # `current` walks down the tree; `parent` remembers the last valid node above `current`.
        current = self.root
        parent = None

        # Loop until `current` falls off the tree into an empty (`None`) child slot.
        while current is not None:
            # Save `current` as `parent` before moving down one level.
            parent = current
            if key < current.key:
                # Rule: Smaller keys always go to the LEFT subtree.
                print(f"  Compare {key} < {current.key} -> go LEFT")
                current = current.left
            elif key > current.key:
                # Rule: Larger keys always go to the RIGHT subtree.
                print(f"  Compare {key} > {current.key} -> go RIGHT")
                current = current.right
            else:
                # Standard BST does not store duplicate keys; abort insertion.
                print(f"  Duplicate key {key} found. Stop.")
                return

        # `current` is now None, and `parent` is the leaf/node where we attach `new_node`.
        if key < parent.key:
            parent.left = new_node
            print(f"  Attached {key} as LEFT child of {parent.key}")
        else:
            parent.right = new_node
            print(f"  Attached {key} as RIGHT child of {parent.key}")

    def search(self, key: int) -> BSTNode | None:
        """Search for `key` in O(h) time, where h is the height of the tree."""
        print(f"\n[SEARCH] Looking for key = {key}")
        # Always start searching from the root.
        current = self.root
        step = 1

        # Keep descending while there are nodes left to inspect.
        while current is not None:
            print(f"  Step {step}: Visiting node {current.key}")
            if key == current.key:
                # Exact match found! Return the node reference.
                print(f"  FOUND {key} at step {step}")
                # STOP HERE FOR CLASS: Show `current` holds the found node and how few steps it took.
                breakpoint()
                return current
            elif key < current.key:
                # Target is smaller: discard the entire right half and move left.
                print(f"  {key} < {current.key} -> go LEFT")
                current = current.left
            else:
                # Target is larger: discard the entire left half and move right.
                print(f"  {key} > {current.key} -> go RIGHT")
                current = current.right
            step += 1

        # If we reach None, the key does not exist anywhere in the tree.
        print(f"  NOT FOUND: reached None after {step - 1} steps")
        return None

    def delete(self, key: int) -> None:
        """Delete `key` from the BST and re-link the modified subtree."""
        print(f"\n[DELETE] Removing key = {key}")
        # Assign the returned subtree root back to `self.root` (handles deleting the root itself).
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node: BSTNode | None, key: int) -> BSTNode | None:
        # Base case: reached an empty branch, so key is not in the tree.
        if node is None:
            print(f"  Reached None; key {key} not found.")
            return None

        # Phase 1: Walk down recursively until we locate the node with `node.key == key`.
        if key < node.key:
            print(f"  {key} < {node.key} -> recurse LEFT")
            node.left = self._delete_recursive(node.left, key)
            return node
        if key > node.key:
            print(f"  {key} > {node.key} -> recurse RIGHT")
            node.right = self._delete_recursive(node.right, key)
            return node

        # Phase 2: We found the target node (`node.key == key`).
        # STOP HERE FOR CLASS: Inspect `node.left` and `node.right` to see which deletion case applies.
        breakpoint()

        # Case 1: Node has NO left child (covers leaf nodes too, because right is also None).
        if node.left is None:
            print(f"  Node {key} has no left child -> replace with right child")
            return node.right

        # Case 2: Node has NO right child (only a left child exists).
        if node.right is None:
            print(f"  Node {key} has no right child -> replace with left child")
            return node.left

        # Case 3: Node has TWO children.
        # Find the smallest key in the right subtree (the Inorder Successor).
        # Why? It is guaranteed to be > everything in `node.left` and < everything else in `node.right`.
        successor = self._min_node(node.right)
        print(f"  Node {key} has 2 children -> inorder successor is {successor.key}")
        # Overwrite current node's key with the successor's key.
        node.key = successor.key
        # Delete the duplicate successor node from the right subtree (guaranteed Case 1 or 2).
        node.right = self._delete_recursive(node.right, successor.key)
        return node

    def _min_node(self, node: BSTNode) -> BSTNode:
        """Return the leftmost (minimum-key) node in a non-empty subtree."""
        current = node
        # Keep following `.left` until there is no smaller child.
        while current.left is not None:
            current = current.left
        return current

    def print_tree(self, node: BSTNode | None = None, prefix: str = "", is_left: bool = True, is_root: bool = True) -> None:
        """Print the tree sideways so students can inspect parent-child links."""
        if is_root:
            node = self.root
            print("\n--- Current BST ---")
            if node is None:
                print("  <empty>")
                return
        if node is None:
            return
        if node.right is not None:
            self.print_tree(node.right, prefix + ("│   " if is_left and not is_root else "    "), False, False)
        connector = "└── " if is_root else ("├── " if is_left else "┌── ")
        print(f"  {prefix}{connector}{node.key}")
        if node.left is not None:
            self.print_tree(node.left, prefix + ("    " if is_left or is_root else "│   "), True, False)


def main() -> None:
    bst = BinarySearchTree()
    keys_to_insert = [50, 30, 70, 20, 40, 60, 80]

    for k in keys_to_insert:
        bst.insert(k)
        bst.print_tree()

    bst.search(40)
    bst.search(99)

    # Delete a leaf (20), then delete the 2-child root (50).
    bst.delete(20)
    bst.print_tree()

    bst.delete(50)
    bst.print_tree()


if __name__ == "__main__":
    main()
