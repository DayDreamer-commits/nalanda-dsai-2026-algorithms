"""Red-Black Tree — Classroom Debugger Teaching Script.

How to present in class:
  1. Run with `F5` in VS Code / PyCharm, OR run `python3 red_black_tree.py`.
  2. Execution STOPS at `breakpoint()` whenever a Red-Red violation is fixed.
  3. Inspect `k.key`, `k.parent.key`, `uncle.key`, `uncle.color`, and `grandparent.key`.
  4. To run without stopping: `PYTHONBREAKPOINT=0 python3 red_black_tree.py`
"""

RED = "RED"
BLACK = "BLACK"


class RBNode:
    """Represents a node in a Red-Black Tree with an explicit parent pointer."""

    def __init__(self, key: int, color: str = RED) -> None:
        self.key: int = key
        # New nodes are always inserted as RED to avoid violating Black-Height!
        self.color: str = color
        self.left: "RBNode | None" = None
        self.right: "RBNode | None" = None
        self.parent: "RBNode | None" = None


class RedBlackTree:
    """Self-balancing Red-Black Tree using a shared BLACK NIL sentinel."""

    def __init__(self) -> None:
        # Shared sentinel leaf: simplifies code because NIL.color is always BLACK.
        self.NIL = RBNode(key=0, color=BLACK)
        self.root: RBNode = self.NIL

    def left_rotate(self, x: RBNode) -> None:
        """Rotate left around `x` while updating parent pointers in both directions."""
        print(f"    [LEFT ROTATE] around {x.key}")
        # `y` is x's right child and will rise to replace `x`.
        y = x.right
        # Move y's left subtree (`T2`) to x's right slot.
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x

        # Connect `y` to `x`'s former parent.
        y.parent = x.parent
        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        # Make `x` the left child of `y`.
        y.left = x
        x.parent = y

    def right_rotate(self, y: RBNode) -> None:
        """Rotate right around `y` while updating parent pointers in both directions."""
        print(f"    [RIGHT ROTATE] around {y.key}")
        # `x` is y's left child and will rise to replace `y`.
        x = y.left
        # Move x's right subtree (`T2`) to y's left slot.
        y.left = x.right
        if x.right != self.NIL:
            x.right.parent = y

        # Connect `x` to `y`'s former parent.
        x.parent = y.parent
        if y.parent == self.NIL:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x

        # Make `y` the right child of `x`.
        x.right = y
        y.parent = x

    def insert(self, key: int) -> None:
        """Insert a new RED node using BST rules, then repair Red-Black invariants."""
        print(f"\n[INSERT] key = {key} (colored RED)")
        new_node = RBNode(key=key, color=RED)
        new_node.left = self.NIL
        new_node.right = self.NIL

        # Step 1: Standard iterative BST insertion tracking `parent`.
        parent = self.NIL
        current = self.root
        while current != self.NIL:
            parent = current
            if new_node.key < current.key:
                current = current.left
            elif new_node.key > current.key:
                current = current.right
            else:
                print(f"  Duplicate key {key} ignored.")
                return

        new_node.parent = parent
        if parent == self.NIL:
            self.root = new_node
            print(f"  Tree was empty -> {key} is root")
        elif new_node.key < parent.key:
            parent.left = new_node
            print(f"  Attached {key} as LEFT child of {parent.key}")
        else:
            parent.right = new_node
            print(f"  Attached {key} as RIGHT child of {parent.key}")

        # Step 2: Repair any Red-Red violation (a RED node with a RED parent).
        self._fix_insert(new_node)

    def _fix_insert(self, k: RBNode) -> None:
        """Fix Red-Red violations using Recoloring (Case 1) or Rotations (Cases 2 & 3)."""
        while k.parent.color == RED:
            grandparent = k.parent.parent
            # STOP HERE FOR CLASS: Red-Red violation detected! Inspect `k`, `k.parent`, `grandparent`.
            breakpoint()

            # Branch A: Parent is the LEFT child of grandparent.
            if k.parent == grandparent.left:
                uncle = grandparent.right
                if uncle.color == RED:
                    # Case 1: Uncle is RED -> flip colors of parent, uncle, and grandparent.
                    print(f"  Case 1 (Red Uncle {uncle.key}): Recolor {k.parent.key}->B, {uncle.key}->B, {grandparent.key}->R")
                    k.parent.color = BLACK
                    uncle.color = BLACK
                    grandparent.color = RED
                    # Move `k` up to grandparent to verify no new Red-Red violation was pushed upward.
                    k = grandparent
                else:
                    # Case 2: Uncle is BLACK & `k` is RIGHT child (Triangle shape) -> Left rotate parent.
                    if k == k.parent.right:
                        print(f"  Case 2 (Triangle at {k.key}): Left rotate parent {k.parent.key}")
                        k = k.parent
                        self.left_rotate(k)
                        grandparent = k.parent.parent
                    # Case 3: Uncle is BLACK & `k` is LEFT child (Line shape) -> Recolor & Right rotate grandparent.
                    print(f"  Case 3 (Line at {k.key}): Recolor {k.parent.key}->B, {grandparent.key}->R, Right rotate {grandparent.key}")
                    k.parent.color = BLACK
                    grandparent.color = RED
                    self.right_rotate(grandparent)

            # Branch B: Parent is the RIGHT child of grandparent (exact mirror of Branch A).
            else:
                uncle = grandparent.left
                if uncle.color == RED:
                    print(f"  Case 1 (Red Uncle {uncle.key}): Recolor {k.parent.key}->B, {uncle.key}->B, {grandparent.key}->R")
                    k.parent.color = BLACK
                    uncle.color = BLACK
                    grandparent.color = RED
                    k = grandparent
                else:
                    if k == k.parent.left:
                        print(f"  Case 2 (Triangle at {k.key}): Right rotate parent {k.parent.key}")
                        k = k.parent
                        self.right_rotate(k)
                        grandparent = k.parent.parent
                    print(f"  Case 3 (Line at {k.key}): Recolor {k.parent.key}->B, {grandparent.key}->R, Left rotate {grandparent.key}")
                    k.parent.color = BLACK
                    grandparent.color = RED
                    self.left_rotate(grandparent)

            if k == self.root:
                break

        # Property 2: The root must ALWAYS be BLACK.
        if self.root.color != BLACK:
            print(f"  Enforcing Root Rule: color root {self.root.key} -> BLACK")
        self.root.color = BLACK

    def print_tree(self, node: RBNode | None = None, prefix: str = "", is_left: bool = True, is_root: bool = True) -> None:
        """Display the tree with [R] / [B] color tags."""
        if is_root:
            node = self.root
            print("\n--- Current Red-Black Tree ---")
            if node == self.NIL:
                print("  <empty>")
                return
        if node is None or node == self.NIL:
            return
        if node.right != self.NIL:
            self.print_tree(node.right, prefix + ("│   " if is_left and not is_root else "    "), False, False)
        connector = "└── " if is_root else ("├── " if is_left else "┌── ")
        tag = "R" if node.color == RED else "B"
        print(f"  {prefix}{connector}{node.key}[{tag}]")
        if node.left != self.NIL:
            self.print_tree(node.left, prefix + ("    " if is_left or is_root else "│   "), True, False)


def main() -> None:
    rbt = RedBlackTree()
    # Inserts 7 keys that exercise root rule, Case 1 (Red Uncle), Case 2 (Triangle), and Case 3 (Line).
    for key in [10, 20, 30, 15, 25, 5, 1]:
        rbt.insert(key)
        rbt.print_tree()


if __name__ == "__main__":
    main()
