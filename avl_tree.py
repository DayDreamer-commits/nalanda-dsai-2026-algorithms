"""AVL Tree — Step-by-Step Classroom Debugger Demo.

Shows height updates, balance factor calculation, and all 4 rotations:
LL (Right Rotate), RR (Left Rotate), LR (Left-Right), and RL (Right-Left).
"""


class AVLNode:
    """Represents a node in an AVL self-balancing tree."""

    def __init__(self, key: int) -> None:
        self.key: int = key
        self.left: "AVLNode | None" = None
        self.right: "AVLNode | None" = None
        # A newly created leaf node always has height 1.
        self.height: int = 1


class AVLTree:
    """Self-balancing Binary Search Tree with explicit rotation tracing."""

    def __init__(self) -> None:
        self.root: AVLNode | None = None

    def get_height(self, node: AVLNode | None) -> int:
        # Return 0 for an empty child so height formulas stay simple.
        if node is None:
            return 0
        return node.height

    def get_balance(self, node: AVLNode | None) -> int:
        # Balance factor = height(left) - height(right).
        if node is None:
            return 0
        left_h = self.get_height(node.left)
        right_h = self.get_height(node.right)
        return left_h - right_h

    def update_height(self, node: AVLNode) -> None:
        # Height is 1 plus the taller of the two subtrees.
        left_h = self.get_height(node.left)
        right_h = self.get_height(node.right)
        node.height = 1 + max(left_h, right_h)

    def rotate_right(self, z: AVLNode) -> AVLNode:
        """Perform a Right Rotation (fixes Left-Left imbalance)."""
        print(f"    [ROTATE RIGHT] around node {z.key}")
        # Step 1: Identify y (left child) and T3 (y's right subtree).
        y = z.left
        t3 = y.right

        # Step 2: Perform rotation by reassigning pointers.
        y.right = z
        z.left = t3

        # Step 3: Update heights bottom-up (z first, then y).
        self.update_height(z)
        self.update_height(y)

        # Return the new subtree root.
        return y

    def rotate_left(self, z: AVLNode) -> AVLNode:
        """Perform a Left Rotation (fixes Right-Right imbalance)."""
        print(f"    [ROTATE LEFT] around node {z.key}")
        # Step 1: Identify y (right child) and T2 (y's left subtree).
        y = z.right
        t2 = y.left

        # Step 2: Perform rotation by reassigning pointers.
        y.left = z
        z.right = t2

        # Step 3: Update heights bottom-up (z first, then y).
        self.update_height(z)
        self.update_height(y)

        return y

    def insert(self, key: int) -> None:
        """Public wrapper to insert a key and update self.root."""
        print(f"\n[INSERT] key = {key}")
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node: AVLNode | None, key: int) -> AVLNode:
        # Step 1: Standard BST recursive insertion.
        if node is None:
            print(f"  Created leaf node {key}")
            return AVLNode(key)

        if key < node.key:
            print(f"  {key} < {node.key} -> go LEFT")
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            print(f"  {key} > {node.key} -> go RIGHT")
            node.right = self._insert_recursive(node.right, key)
        else:
            # Duplicate keys are ignored.
            return node

        # Step 2: Update the height of this ancestor node.
        self.update_height(node)

        # Step 3: Compute balance factor to check if this node became unbalanced.
        balance = self.get_balance(node)
        print(f"  Back at node {node.key}: height={node.height}, balance={balance}")

        # Step 4: Handle the 4 imbalance cases.
        # Case 1: Left-Left (LL)
        if balance > 1 and key < node.left.key:
            print(f"  LL Imbalance at {node.key}!")
            return self.rotate_right(node)

        # Case 2: Right-Right (RR)
        if balance < -1 and key > node.right.key:
            print(f"  RR Imbalance at {node.key}!")
            return self.rotate_left(node)

        # Case 3: Left-Right (LR)
        if balance > 1 and key > node.left.key:
            print(f"  LR Imbalance at {node.key}! (Left rotate child, then Right rotate parent)")
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        # Case 4: Right-Left (RL)
        if balance < -1 and key < node.right.key:
            print(f"  RL Imbalance at {node.key}! (Right rotate child, then Left rotate parent)")
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def print_tree(self, node: AVLNode | None = None, prefix: str = "", is_left: bool = True, is_root: bool = True) -> None:
        """Display tree with each node's height and balance factor."""
        if is_root:
            node = self.root
            print("\n--- Current AVL Tree ---")
            if node is None:
                print("  <empty>")
                return
        if node is None:
            return
        if node.right is not None:
            self.print_tree(node.right, prefix + ("│   " if is_left and not is_root else "    "), False, False)
        connector = "└── " if is_root else ("├── " if is_left else "┌── ")
        bf = self.get_balance(node)
        print(f"  {prefix}{connector}{node.key} (h={node.height}, bf={bf})")
        if node.left is not None:
            self.print_tree(node.left, prefix + ("    " if is_left or is_root else "│   "), True, False)


def main() -> None:
    avl = AVLTree()
    # This sequence triggers RR (10,20,30), RL (40,35), LL (5,2), and LR (7) rotations.
    sequence = [10, 20, 30, 40, 35, 5, 2, 7]

    for key in sequence:
        avl.insert(key)
        avl.print_tree()


if __name__ == "__main__":
    main()
