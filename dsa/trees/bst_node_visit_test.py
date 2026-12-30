import pytest
from bst_node import BSTNode
from user import User, get_users

run_cases = [
    pytest.param(4, [User(7), User(0), User(11), User(8)]),
    pytest.param(6, [User(10), User(5), User(0), User(9), User(16), User(17)]),
]

submit_cases = [
    pytest.param(
        12,
        [
            User(34),
            User(22),
            User(2),
            User(19),
            User(17),
            User(10),
            User(11),
            User(18),
            User(30),
            User(27),
            User(23),
            User(33),
        ],
        marks=pytest.mark.submit,
    ),
    pytest.param(0, [], marks=pytest.mark.submit),
]


def print_tree(bst_node):
    lines = []
    format_tree_string(bst_node, lines)
    print("\n".join(lines))


def format_tree_string(bst_node, lines, level=0):
    if bst_node is not None:
        format_tree_string(bst_node.right, lines, level + 1)
        lines.append(" " * 4 * level + "> " + str(bst_node.val))
        format_tree_string(bst_node.left, lines, level + 1)


@pytest.mark.parametrize(("num_characters", "expected"), run_cases + submit_cases)
def test_preorder(num_characters, expected):
    characters = get_users(num_characters)
    bst = BSTNode()
    for character in characters:
        bst.insert(character)
    print("\n=====================================")
    print("Tree:")
    print("-------------------------------------")
    print(print_tree(bst))
    print("-------------------------------------\n")
    print(f"Expected: {expected}")
    actual = bst.preorder([])
    print(f"Actual:   {actual}")
    assert expected == actual





run_cases2 = [
    pytest.param(4, [User(0), User(8), User(11), User(7)]),
    pytest.param(6, [User(0), User(9), User(5), User(17), User(16), User(10)]),
]

submit_cases2 = [
    pytest.param(
        12,
        [
            User(11),
            User(10),
            User(18),
            User(17),
            User(19),
            User(2),
            User(23),
            User(27),
            User(33),
            User(30),
            User(22),
            User(34),
        ],
        marks=pytest.mark.submit,
    ),
]


@pytest.mark.parametrize(("num_characters", "expected"), run_cases2 + submit_cases2)
def test_postorder(num_characters, expected):
    characters = get_users(num_characters)
    bst = BSTNode()
    for character in characters:
        bst.insert(character)
    print("\n=====================================")
    print("Tree:")
    print("-------------------------------------")
    print(print_tree(bst))
    print("-------------------------------------\n")
    print(f"Expected: {expected}")
    actual = bst.postorder([])
    print(f"Actual:   {actual}")
    assert expected == actual


run_cases3 = [
    pytest.param(4, [User(0), User(7), User(8), User(11)]),
    pytest.param(6, [User(0), User(5), User(9), User(10), User(16), User(17)]),
]

submit_cases3 = [
    pytest.param(
        12,
        [
            User(2),
            User(10),
            User(11),
            User(17),
            User(18),
            User(19),
            User(22),
            User(23),
            User(27),
            User(30),
            User(33),
            User(34),
        ],
        marks=pytest.mark.submit,
    ),
]

@pytest.mark.parametrize(("num_characters", "expected"), run_cases3 + submit_cases3)
def test_inorder(num_characters, expected):
    characters = get_users(num_characters)
    bst = BSTNode()
    for character in characters:
        bst.insert(character)
    print("\n=====================================")
    print("Tree:")
    print("-------------------------------------")
    print(print_tree(bst))
    print("-------------------------------------\n")
    print(f"Expected: {expected}")
    actual = bst.inorder([])
    print(f"Actual:   {actual}")
    assert expected == actual

