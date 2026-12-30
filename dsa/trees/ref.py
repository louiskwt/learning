from bst_node import BSTNode


def ref_implementation(bst_node, val):
    if not bst_node.val:
        bst_node.val = val
        return

    if bst_node.val == val:
        return

    if val < bst_node.val:
        if bst_node.left:
            ref_implementation(bst_node.left, val)
            return
        bst_node.left = BSTNode(val)
        return

    if bst_node.right:
        ref_implementation(bst_node.right, val)
        return
    bst_node.right = BSTNode(val)


def ref_inorder(bst_node, values):
    if bst_node is None:
        return values
    ref_inorder(bst_node.left, values)
    values.append(bst_node.val)
    ref_inorder(bst_node.right, values)
    return values
