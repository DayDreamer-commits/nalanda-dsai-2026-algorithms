"""AVL Tree — Classroom Debugger Teaching Script.

How to present in class:
  1. Run with `F5` in VS Code / PyCharm, OR run `python3 avl_tree.py` in terminal.
  2. Execution STOPS at each `breakpoint()` when an imbalance (|bf| > 1) occurs.
  3. Inspect `node.key`, `node.height`, `balance`, and child pointers during rotations.
  4. To run without stopping: `PYTHONBREAKPOINT=0 python3 avl_tree.py`
"""


class AVLNode:
    """Represents a node in an AVL self-balancing Binary Search Tree."""

    def __init__(self, key: int) -> None:
        self.key: int = key
        self.left: "AVLNode | None" = None
        self.right: "AVLNode | None" = None
        # Every newly inserted leaf starts with height = 1.
        self.height: int = 1


class AVLTree:
    """Self-balancing BST that keeps |height(left) - height(right)| <= 1."""

    def __init__(self) -> None:
        self.root: AVLNode | None = None

    def get_height(self, node: AVLNode | None) -> int:
        # Null children contribute height 0 so leaf height = 1 + max(0, 0) = 1.
        if node is None:
            return 0
        return node.height

    def get_balance(self, node: AVLNode | None) -> int:
        # Balance Factor (bf) = height(left) - height(right).
        # Valid AVL values: -1, 0, +1. Anything else (+2 or -2) triggers a rotation.
        if node is None:
            return 0
        left_h = self.get_height(node.left)
        right_h = self.get_height(node.right)
        return left_h - right_h

    def update_height(self, node: AVLNode) -> None:
        # Recompute height from children after any insertion or rotation.
        left_h = self.get_height(node.left)
        right_h = self.get_height(node.right)
        node.height = 1 + max(left_h, right_h)

    def rotate_right(self, z: AVLNode) -> AVLNode:
        """Right Rotation around `z` (fixes Left-Left heavy tree).

             z                y
            / \\              / \\
           y   T4    ==>    x   z
          / \\                  / \\
         x   T3               T3  T4
        """
        print(f"    [ROTATE RIGHT] around node {z.key}")
        # Step 1: Grab `y` (left child) and `t3` (y's right subtree, which will move to z).
        y = z.left
        t3 = y.right

        # Step 2: Rewire pointers: `z` becomes right child of `y`; `t3` becomes left child of `z`.
        y.right = z
        z.left = t3

        # Step 3: Update heights bottom-up (`z` is now lower than `y`, so update `z` first!).
        self.update_height(z)
        self.update_height(y)

        # Return `y` as the new root of this rotated subtree.
        return y

    def rotate_left(self, z: AVLNode) -> AVLNode:
        """Left Rotation around `z` (fixes Right-Right heavy tree).

           z                  y
          / \\                / \\
         T1  y      ==>     z   x
            / \\            / \\
           T2  x          T1  T2
        """
        print(f"    [ROTATE LEFT] around node {z.key}")
        # Step 1: Grab `y` (right child) and `t2` (y's left subtree, which will move to z).
        y = z.right
        t2 = y.left

        # Step 2: Rewire pointers: `z` becomes left child of `y`; `t2` becomes right child of `z`.
        y.left = z
        z.right = t2

        # Step 3: Update heights bottom-up (`z` first, then `y`).
        self.update_height(z)
        self.update_height(y)

        return y

    def insert(self, key: int) -> None:
        """Insert `key` and rebalance ancestors on the recursion unwind."""
        print(f"\n[INSERT] key = {key}")
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node: AVLNode | None, key: int) -> AVLNode:
        # Phase 1: Standard BST recursive insertion.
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
            # Duplicate keys are not inserted.
            return node

        # Phase 2: Unwinding recursion — update height of this ancestor.
        self.update_height(node)

        # Phase 3: Check Balance Factor to see if this ancestor became unbalanced.
        balance = self.get_balance(node)
        print(f"  Back at node {node.key}: height={node.height}, balance={balance}")

        # Phase 4: If |balance| > 1, STOP and show students which of the 4 cases occurred.
        if balance > 1 or balance < -1:
            # STOP HERE FOR CLASS: Inspect `node.key`, `balance`, and child keys before rotating!
            breakpoint()

        # Case 1: Left-Left (LL) -> Single Right Rotation.
        if balance > 1 and key < node.left.key:
            print(f"  LL Imbalance at {node.key}!")
            return self.rotate_right(node)

        # Case 2: Right-Right (RR) -> Single Left Rotation.
        if balance < -1 and key > node.right.key:
            print(f"  RR Imbalance at {node.key}!")
            return self.rotate_left(node)

        # Case 3: Left-Right (LR) -> Double Rotation (Left on child, then Right on parent).
        if balance > 1 and key > node.left.key:
            print(f"  LR Imbalance at {node.key}! (Left rotate child, then Right rotate parent)")
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        # Case 4: Right-Left (RL) -> Double Rotation (Right on child, then Left on parent).
        if balance < -1 and key < node.right.key:
            print(f"  RL Imbalance at {node.key}! (Right rotate child, then Left rotate parent)")
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        # Node is balanced; return it unchanged.
        return node

    def print_tree(self, node: AVLNode | None = None, prefix: str = "", is_left: bool = True, is_root: bool = True) -> None:
        """Display tree with each node's height `h` and balance factor `bf`."""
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
    # Carefully chosen sequence to demonstrate all 4 rotations in class:
    # 10, 20, 30 -> RR (Left Rotate)
    # 40, 35     -> RL (Right Rotate + Left Rotate)
    # 5, 2       -> LL (Right Rotate)
    # 7          -> LR (Left Rotate + Right Rotate)
    sequence = [10, 20, 30, 40, 35, 5, 2, 7]

    for key in sequence:
        avl.insert(key)
        avl.print_tree()


if __name__ == "__main__":
    main()
