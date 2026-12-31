import pytest
from adjacency_list import Graph

run_cases = [
    pytest.param(
        [
            (0, 1),
            (2, 0),
        ],
        (
            [
                (1, 0),
                (1, 2),
                (2, 0),
            ],
            [True, False, True],
        ),
        id="three-edges-checked",
    ),
    pytest.param(
        [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 5),
        ],
        (
            [
                (0, 1),
                (1, 2),
                (0, 4),
                (2, 5),
                (5, 0),
            ],
            [True, True, False, False, False],
        ),
        id="five-edges-checked",
    ),
]

submit_cases = [
    pytest.param(
        [
            (0, 1),
            (2, 4),
            (2, 1),
            (3, 1),
            (4, 5),
        ],
        (
            [
                (5, 4),
                (1, 5),
                (0, 4),
                (2, 5),
                (1, 3),
            ],
            [True, False, False, False, True],
        ),
        marks=pytest.mark.submit,
        id="submit-edges",
    ),
]


@pytest.mark.parametrize(("edges_to_add", "edges_to_check"), run_cases + submit_cases)
def test_adjacency_list_edges(edges_to_add, edges_to_check):
    print("\n---------------------------------")
    graph = Graph()
    for edge in edges_to_add:
        graph.add_edge(edge[0], edge[1])
        print(f"Added edge: {edge}")
    actual = []
    for i, edge in enumerate(edges_to_check[0]):
        exists = graph.edge_exists(edge[0], edge[1])
        actual.append(exists)
        print(f"{edge} exists:")
        print(f" - Expecting: {edges_to_check[1][i]}")
        print(f" - Actual: {exists}")
    assert actual == edges_to_check[1]
