"""AVL Tree — Classroom Debugger Teaching Script.

How to present in class:
  1. Run with `F5` in VS Code / PyCharm, OR run `python3 avl_tree.py` in terminal.
  2. Execution STOPS at each `breakpoint()` BEFORE and AFTER every rotation.
  3. Inspect `z.key`, `y.key`, `moving_subtree`, `balance`, and the BEFORE/AFTER ASCII trees.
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
        y = z.left
        t3 = y.right
        # Expose the moving subtree key in the Debugger Variables pane.
        moving_subtree = t3.key if t3 else None

        print(f"\n    [ROTATE RIGHT] pivot z={z.key}, new_root y={y.key}, moving_subtree(t3)={moving_subtree}")
        self.print_subtree(z, "BEFORE Right Rotation")

        # SPEAK TO CLASS (Stop 1 — Before Right Rotation):
        # "Look at the BEFORE tree: z is left-heavy. y is about to rise above z.
        #  Notice `moving_subtree` (t3): when y rises, y's right child t3 detaches from y
        #  and becomes z's new left child so BST order (y < t3 < z) stays valid."
        breakpoint()

        # Rewire pointers: `z` becomes right child of `y`; `t3` becomes left child of `z`.
        y.right = z
        z.left = t3

        # Update heights bottom-up (`z` is now lower than `y`, so update `z` first!).
        self.update_height(z)
        self.update_height(y)

        self.print_subtree(y, "AFTER Right Rotation")
        # SPEAK TO CLASS (Stop 2 — After Right Rotation):
        # "Now y is the new subtree root, z dropped to the right, and both heights/balances are restored!"
        breakpoint()

        return y

    def rotate_left(self, z: AVLNode) -> AVLNode:
        """Left Rotation around `z` (fixes Right-Right heavy tree).

           z                  y
          / \\                / \\
         T1  y      ==>     z   x
            / \\            / \\
           T2  x          T1  T2
        """
        y = z.right
        t2 = y.left
        # Expose the moving subtree key in the Debugger Variables pane.
        moving_subtree = t2.key if t2 else None

        print(f"\n    [ROTATE LEFT] pivot z={z.key}, new_root y={y.key}, moving_subtree(t2)={moving_subtree}")
        self.print_subtree(z, "BEFORE Left Rotation")

        # SPEAK TO CLASS (Stop 1 — Before Left Rotation):
        # "Look at the BEFORE tree: z is right-heavy. y will rotate up to replace z.
        #  Watch `moving_subtree` (t2): it detaches from y.left and attaches to z.right
        #  because every key in t2 satisfies z < t2 < y."
        breakpoint()

        # Rewire pointers: `z` becomes left child of `y`; `t2` becomes right child of `z`.
        y.left = z
        z.right = t2

        # Update heights bottom-up (`z` first, then `y`).
        self.update_height(z)
        self.update_height(y)

        self.print_subtree(y, "AFTER Left Rotation")
        # SPEAK TO CLASS (Stop 2 — After Left Rotation):
        # "Rotation complete: y is now the balanced parent of z and x, with bf back in {-1, 0, +1}."
        breakpoint()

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
            return node

        # Phase 2: Unwinding recursion — update height of this ancestor.
        self.update_height(node)

        # Phase 3: Check Balance Factor to see if this ancestor became unbalanced.
        balance = self.get_balance(node)
        print(f"  Back at node {node.key}: height={node.height}, balance={balance}")

        # Case 1: Left-Left (LL) -> Single Right Rotation.
        if balance > 1 and key < node.left.key:
            print(f"  LL Imbalance at {node.key} (bf={balance})!")
            return self.rotate_right(node)

        # Case 2: Right-Right (RR) -> Single Left Rotation.
        if balance < -1 and key > node.right.key:
            print(f"  RR Imbalance at {node.key} (bf={balance})!")
            return self.rotate_left(node)

        # Case 3: Left-Right (LR) -> Double Rotation (Left on child, then Right on parent).
        if balance > 1 and key > node.left.key:
            print(f"  LR Imbalance at {node.key} (bf={balance})! Step 1: Left rotate child; Step 2: Right rotate parent.")
            # SPEAK TO CLASS (LR Double Rotation):
            # "Here `balance > +1` AND the new key went into the RIGHT subtree of the left child.
            #  A single right rotation cannot fix a zig-zag! So we first rotate_left(node.left)
            #  to straighten it into an LL line, then rotate_right(node)."
            breakpoint()
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        # Case 4: Right-Left (RL) -> Double Rotation (Right on child, then Left on parent).
        if balance < -1 and key < node.right.key:
            print(f"  RL Imbalance at {node.key} (bf={balance})! Step 1: Right rotate child; Step 2: Left rotate parent.")
            # SPEAK TO CLASS (RL Double Rotation):
            # "Here `balance < -1` AND the new key went into the LEFT subtree of the right child.
            #  We first straighten the zig-zag with rotate_right(node.right), then rotate_left(node)."
            breakpoint()
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def print_subtree(self, node: AVLNode | None, title: str) -> None:
        """Print a local subtree during a rotation so students see Before -> After."""
        print(f"    --- {title} ---")
        self._print_ascii(node, "    ", True, True)

    def print_tree(self) -> None:
        """Display the full AVL tree with each node's height `h` and balance factor `bf`."""
        print("\n--- Current Full AVL Tree ---")
        if self.root is None:
            print("  <empty>")
            return
        self._print_ascii(self.root, "  ", True, True)

    def _print_ascii(self, node: AVLNode | None, prefix: str, is_left: bool, is_root: bool) -> None:
        if node is None:
            return
        if node.right is not None:
            self._print_ascii(node.right, prefix + ("│   " if is_left and not is_root else "    "), False, False)
        connector = "└── " if is_root else ("├── " if is_left else "┌── ")
        bf = self.get_balance(node)
        print(f"{prefix}{connector}{node.key} (h={node.height}, bf={bf})")
        if node.left is not None:
            self._print_ascii(node.left, prefix + ("    " if is_left or is_root else "│   "), True, False)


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
