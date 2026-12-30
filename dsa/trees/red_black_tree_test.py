
import pytest
from red_black_tree import RBTree

# ref module is hidden because it has the solution!
from rb_tree_ref import (
    ref_implementation,
    ref_inorder,
    ref_impl_left,
    ref_impl_right,
    ref_compare,
    ref_impl_ins,
)
from user import get_users

run_cases = [
    pytest.param(4),
    pytest.param(8),
]

submit_cases = [
    pytest.param(10, marks=pytest.mark.submit),
]


@pytest.mark.parametrize("num_users", run_cases + submit_cases)
def test_rb_tree(num_users):
    users = get_users(num_users)
    ref_tree = RBTree()
    for user in users:
        ref_implementation(ref_tree, user)
    print("\n============ NEW TEST ===============")
    actual_tree = RBTree()
    for user in users:
        print(f"Inserting {user} into tree...")
        actual_tree.insert(user)
    print("-------------------------------------")
    print("Expecting Tree:")
    print("-------------------------------------")
    print_tree(ref_tree)
    print("-------------------------------------")
    print("Actual Tree:")
    print("-------------------------------------")
    print_tree(actual_tree)
    print("-------------------------------------")
    assert ref_inorder(actual_tree.root, []) == ref_inorder(ref_tree.root, [])


def print_tree(node):
    lines = []
    format_tree_string(node.root, lines)
    print("\n".join(lines))


def format_tree_string(node, lines, level=0):
    if node.val is not None:
        format_tree_string(node.right, lines, level + 1)
        lines.append(
            " " * 4 * level
            + "> "
            + str(node.val)
            + " "
            + ("[red]" if node.red else "[black]")
        )
        format_tree_string(node.left, lines, level + 1)

run_cases2 = [
    pytest.param(4),
]

submit_cases2 = [
    pytest.param(10, marks=pytest.mark.submit),
]


@pytest.mark.parametrize("num_users", run_cases2 + submit_cases2)
def test_rotations(num_users):
    users = get_users(num_users)
    tree = RBTree()
    reference_tree = RBTree()
    for user in users:
        tree.insert(user)
        reference_tree.insert(user)
    print("\n=====================================")
    print("Starting Tree:")
    print("-------------------------------------")
    print_tree(tree)
    print("-------------------------------------")

    assert rotate_and_compare(
        tree, tree.root, reference_tree, reference_tree.root, "left"
    )
    assert rotate_and_compare(
        tree, tree.root, reference_tree, reference_tree.root, "right"
    )
    assert rotate_and_compare(
        tree, tree.root.right, reference_tree, reference_tree.root.right, "left"
    )
    assert rotate_and_compare(
        tree, tree.root.left, reference_tree, reference_tree.root.left, "right"
    )


def rotate_and_compare(tree, node, reference_tree, reference_node, direction):
    print(f"Rotating {direction} at {node.val}...")
    print("-------------------------------------")
    if direction == "left":
        tree.rotate_left(node)
        ref_impl_left(reference_tree, reference_node)
    else:
        tree.rotate_right(node)
        ref_impl_right(reference_tree, reference_node)
    print("Expected Tree:")
    print("-------------------------------------")
    print_tree(reference_tree)
    print("-------------------------------------")
    print("Actual Tree:")
    print("-------------------------------------")
    print_tree(tree)
    print("-------------------------------------")
    return ref_compare(tree.root, reference_tree.root)

run_cases = [
    pytest.param([3, 1, 2], id="left-right rotation"),
    pytest.param(get_users(4)),
]

submit_cases = [
    pytest.param(get_users(10), marks=pytest.mark.submit),
]


@pytest.mark.parametrize("values", run_cases + submit_cases)
def test_fix_insert(values):
    tree = RBTree()
    reference_tree = RBTree()
    for value in values:
        tree.insert(value)
        ref_impl_ins(reference_tree, value)
    print("\n=====================================")
    print("Expected:")
    print("-------------------------------------")
    print(print_tree(reference_tree))
    print("-------------------------------------\n")
    print("Actual:")
    print("-------------------------------------")
    print(print_tree(tree))
    print("-------------------------------------\n")
    assert print_tree(tree) == print_tree(reference_tree)