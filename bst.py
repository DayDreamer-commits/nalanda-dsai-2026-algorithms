"""Binary Search Tree (BST) — Step-by-Step Classroom Debugger Demo.

Run with a debugger (VS Code F5 / pdb) and set a breakpoint on `main()`.
Step into (`F11`) `insert`, `search`, and `delete` to watch `current` move.
"""


class BSTNode:
    """Represents a single node in the Binary Search Tree."""

    def __init__(self, key: int) -> None:
        # Store the integer value used for ordering.
        self.key: int = key
        # Point to the left child (all keys < self.key).
        self.left: "BSTNode | None" = None
        # Point to the right child (all keys > self.key).
        self.right: "BSTNode | None" = None


class BinarySearchTree:
    """Manages BST insert, search, delete, and ASCII visualization."""

    def __init__(self) -> None:
        # Start with an empty tree (root is None).
        self.root: BSTNode | None = None

    def insert(self, key: int) -> None:
        """Insert a key into the BST and print each comparison step."""
        print(f"\n[INSERT] Starting insertion of key = {key}")
        # Create the new node before finding its position.
        new_node = BSTNode(key)

        # Case 1: If the tree is empty, new_node becomes the root.
        if self.root is None:
            self.root = new_node
            print(f"  Tree was empty. Set root = {key}")
            return

        # Start traversal at the root node.
        current = self.root
        parent = None

        # Walk down the tree until we hit a None child slot.
        while current is not None:
            parent = current
            if key < current.key:
                # Key is smaller: move to the left subtree.
                print(f"  Compare {key} < {current.key} -> go LEFT")
                current = current.left
            elif key > current.key:
                # Key is larger: move to the right subtree.
                print(f"  Compare {key} > {current.key} -> go RIGHT")
                current = current.right
            else:
                # Duplicate key found: do not insert again.
                print(f"  Duplicate key {key} found. Stop.")
                return

        # Attach new_node to the left or right of parent.
        if key < parent.key:
            parent.left = new_node
            print(f"  Attached {key} as LEFT child of {parent.key}")
        else:
            parent.right = new_node
            print(f"  Attached {key} as RIGHT child of {parent.key}")

    def search(self, key: int) -> BSTNode | None:
        """Search for a key and return the matching node or None."""
        print(f"\n[SEARCH] Looking for key = {key}")
        current = self.root
        step = 1

        while current is not None:
            print(f"  Step {step}: Visiting node {current.key}")
            if key == current.key:
                print(f"  FOUND {key} at step {step}")
                return current
            elif key < current.key:
                print(f"  {key} < {current.key} -> go LEFT")
                current = current.left
            else:
                print(f"  {key} > {current.key} -> go RIGHT")
                current = current.right
            step += 1

        print(f"  NOT FOUND: reached None after {step - 1} steps")
        return None

    def delete(self, key: int) -> None:
        """Delete a key from the BST while preserving the BST property."""
        print(f"\n[DELETE] Removing key = {key}")
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node: BSTNode | None, key: int) -> BSTNode | None:
        # Base case: key does not exist in this subtree.
        if node is None:
            print(f"  Reached None; key {key} not found.")
            return None

        # Step 1: Locate the node to delete.
        if key < node.key:
            print(f"  {key} < {node.key} -> recurse LEFT")
            node.left = self._delete_recursive(node.left, key)
            return node
        if key > node.key:
            print(f"  {key} > {node.key} -> recurse RIGHT")
            node.right = self._delete_recursive(node.right, key)
            return node

        # Step 2: Node found (node.key == key). Handle 3 cases:
        # Case A: Leaf node or only right child.
        if node.left is None:
            print(f"  Node {key} has no left child -> replace with right child")
            return node.right

        # Case B: Only left child.
        if node.right is None:
            print(f"  Node {key} has no right child -> replace with left child")
            return node.left

        # Case C: Two children -> find inorder successor (smallest in right subtree).
        successor = self._min_node(node.right)
        print(f"  Node {key} has 2 children -> inorder successor is {successor.key}")
        # Copy successor's key into current node.
        node.key = successor.key
        # Delete the duplicate successor from the right subtree.
        node.right = self._delete_recursive(node.right, successor.key)
        return node

    def _min_node(self, node: BSTNode) -> BSTNode:
        # Keep moving left until there is no smaller node.
        current = node
        while current.left is not None:
            current = current.left
        return current

    def print_tree(self, node: BSTNode | None = None, prefix: str = "", is_left: bool = True, is_root: bool = True) -> None:
        """Print the tree sideways so students can inspect structure."""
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

    # Delete a leaf (20), a 1-child/2-child node (50 root).
    bst.delete(20)
    bst.print_tree()

    bst.delete(50)
    bst.print_tree()


if __name__ == "__main__":
    main()
