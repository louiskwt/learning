import pytest
from hashmap import HashMap
from user import User2, User, get_users, get_users2

run_cases = [
    pytest.param(8, get_users(2), [3, 6]),
]

submit_cases = [
    pytest.param(
        512,
        get_users(6),
        [360, 487, 150, 458, 112, 50],
        marks=pytest.mark.submit,
    ),
]


@pytest.mark.parametrize(
    ("size", "users", "expected_indexes"), run_cases + submit_cases
)
def test_hash(size, users, expected_indexes):
    print("\n---------------------------------")
    print(f" * HashMap size: {size}")
    hm = HashMap(size)
    actual = []
    for i, user in enumerate(users):
        index = hm.key_to_index(user.user_name)
        print(f"  Expect  {user.user_name} -> {expected_indexes[i]}")
        print(f"  Actual  {user.user_name} -> {index}")
        actual.append(index)
    assert actual == expected_indexes

run_cases2 = [
    pytest.param(
        4,
        get_users2(2),
        [
            None,
            None,
            ("Dave#3", User2(3, 50, "Clerk")),
            ("Shelley#2", User2(2, 51, "Clerk")),
        ],
    ),
]

submit_cases2 = [
    pytest.param(
        16,
        [
            User2(9, 44, "Designer"),
            User2(0, 47, "Engineer"),
            User2(11, 21, "Engineer"),
            User2(5, 54, "Engineer"),
            User2(17, 57, "Engineer"),
            User2(19, 40, "Engineer"),
        ],
        [
            ("Burry#9", User2(9, 44, "Designer")),
            None,
            ("Blake#0", User2(0, 47, "Engineer")),
            ("Shipley#11", User2(11, 21, "Engineer")),
            None,
            None,
            None,
            ("John#5", User2(5, 54, "Engineer")),
            None,
            None,
            ("Lippmann#17", User2(17, 57, "Engineer")),
            None,
            ("Blake#19", User2(19, 40, "Engineer")),
            None,
            None,
            None,
        ],
        marks=pytest.mark.submit,
    ),
]


@pytest.mark.parametrize(
    ("size", "users", "expected_hashmap"), run_cases2 + submit_cases2
)
def test_insert(size, users, expected_hashmap):
    print("\n---------------------------------")
    print("Inputs:")
    print(f" * HashMap size: {size}")
    hm = HashMap(size)
    for user in users:
        hm.insert(user.user_name, user)
        print(f"Inserted ({user.user_name}, {user})")

    print("Expected:")
    for i, item in enumerate(expected_hashmap):
        print(f"  [{i}] {item}")

    actual = hashmap_to_list(hm)
    print("Actual:")
    for i, item in enumerate(actual):
        print(f"  [{i}] {item}")
    assert actual == expected_hashmap


def hashmap_to_list(hm):
    return [v for v in hm.hashmap]

run_cases3 = [
    pytest.param(
        512,
        [User2(1, 30, "Engineer"), User2(2, 25, "Designer")],
        [
            ("Ricky#1", User2(1, 30, "Engineer")),
            ("Shelley#2", User2(2, 25, "Designer")),
            ("FakeyFaker#2", None),
        ],
    ),
]

submit_cases3 = [
    pytest.param(
        1028,
        [User2(4, 36, "Clerk"), User2(5, 29, "Chef"), User2(6, 55, "Pilot")],
        [
            ("George#4", User2(4, 36, "Clerk")),
            ("John#5", User2(5, 29, "Chef")),
            ("Blake#1", None),
        ],
        marks=pytest.mark.submit,
    ),
]


@pytest.mark.parametrize(
    ("size", "users", "expected_hashmap"), run_cases3 + submit_cases3
)
def test_get(size, users, expected_hashmap):
    print("\n---------------------------------")
    print("Inputs:")
    print(f" * HashMap size: {size}")
    hm = HashMap(size)
    for user in users:
        hm.insert(user.user_name, user)
        print(f"   * Inserted ({user.user_name}, {user})")

    for user_name, expected in expected_hashmap:
        if expected is None:
            expected_error = "sorry, key not found"
            print(f"Get {user_name}:")
            print(f"   * Expect exception: {expected_error}")
            with pytest.raises(Exception, match=f"^{expected_error}$") as error:
                hm.get(user_name)
            print(f"   * Actual exception: {error.value}")
        else:
            result = hm.get(user_name)
            print(f"Get {user_name}:")
            print(f"   * Expect: {expected}")
            print(f"   * Actual: {result}")
            assert result == expected