from red_black_tree import RBNode, RBTree


def ref_implementation(tree: RBTree, val) -> None:
    _rb_bst_insert(tree, val)


def ref_impl_ins(tree: RBTree, val) -> None:
    new_node = _rb_bst_insert(tree, val)
    if new_node is None:
        return
    _ref_fix_insert(tree, new_node)


def _rb_bst_insert(tree: RBTree, val) -> RBNode | None:
    new_node = RBNode(val)
    new_node.parent = None
    new_node.left = tree.nil
    new_node.right = tree.nil
    new_node.red = True

    parent = None
    current = tree.root
    while current is not tree.nil:
        parent = current
        if new_node.val < current.val:
            current = current.left
        elif new_node.val > current.val:
            current = current.right
        else:
            return None

    new_node.parent = parent
    if parent is None:
        tree.root = new_node
        return new_node
    if new_node.val < parent.val:
        parent.left = new_node
        return new_node
    parent.right = new_node
    return new_node


def _ref_fix_insert(tree: RBTree, current: RBNode) -> None:
    while (
        current is not tree.root
        and current.parent is not None
        and current.parent.red
    ):
        parent = current.parent
        grandparent = parent.parent
        if grandparent is None:
            break

        if parent is grandparent.right:
            uncle = grandparent.left
            if uncle.red:
                uncle.red = False
                parent.red = False
                grandparent.red = True
                current = grandparent
            else:
                if current is parent.left:
                    current = parent
                    ref_impl_right(tree, current)
                current.parent.red = False
                current.parent.parent.red = True
                ref_impl_left(tree, current.parent.parent)
        else:
            uncle = grandparent.right
            if uncle.red:
                uncle.red = False
                parent.red = False
                grandparent.red = True
                current = grandparent
            else:
                if current is parent.right:
                    current = parent
                    ref_impl_left(tree, current)
                current.parent.red = False
                current.parent.parent.red = True
                ref_impl_right(tree, current.parent.parent)

    tree.root.red = False


def ref_impl_left(tree: RBTree, pivot_parent: RBNode) -> None:
    if pivot_parent is tree.nil or pivot_parent.right is tree.nil:
        return

    pivot = pivot_parent.right
    pivot_parent.right = pivot.left
    if pivot.left is not tree.nil:
        pivot.left.parent = pivot_parent

    pivot.parent = pivot_parent.parent
    if pivot_parent.parent is None:
        tree.root = pivot
    elif pivot_parent.parent.left is pivot_parent:
        pivot_parent.parent.left = pivot
    else:
        pivot_parent.parent.right = pivot

    pivot.left = pivot_parent
    pivot_parent.parent = pivot


def ref_impl_right(tree: RBTree, pivot_parent: RBNode) -> None:
    if pivot_parent is tree.nil or pivot_parent.left is tree.nil:
        return

    pivot = pivot_parent.left
    pivot_parent.left = pivot.right
    if pivot.right is not tree.nil:
        pivot.right.parent = pivot_parent

    pivot.parent = pivot_parent.parent
    if pivot_parent.parent is None:
        tree.root = pivot
    elif pivot_parent.parent.right is pivot_parent:
        pivot_parent.parent.right = pivot
    else:
        pivot_parent.parent.left = pivot

    pivot.right = pivot_parent
    pivot_parent.parent = pivot


def ref_inorder(node, values):
    if node is None or node.val is None:
        return values
    ref_inorder(node.left, values)
    values.append(node.val)
    ref_inorder(node.right, values)
    return values


def ref_compare(node, reference_node) -> bool:
    if node is None and reference_node is None:
        return True
    if node is None or reference_node is None:
        return False
    if node.val is None and reference_node.val is None:
        return True
    if node.val is None or reference_node.val is None:
        return False
    if node.val != reference_node.val or node.red != reference_node.red:
        return False

    node_parent = None if node.parent is None else node.parent.val
    ref_parent = None if reference_node.parent is None else reference_node.parent.val
    if node_parent != ref_parent:
        return False

    return ref_compare(node.left, reference_node.left) and ref_compare(
        node.right, reference_node.right
    )

