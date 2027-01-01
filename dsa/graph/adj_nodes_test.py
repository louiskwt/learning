import pytest
from adj_nodes import Graph

run_cases = [
    pytest.param(
        [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 5),
        ],
        ([0, 1, 2, 3, 4, 5], [{1}, {0, 2}, {1, 3}, {2, 4}, {3, 5}, {4}]),
        id="linear-graph",
    ),
    pytest.param(
        [
            (0, 1),
            (0, 2),
            (0, 3),
            (1, 2),
            (1, 3),
        ],
        ([0, 1, 2, 3], [{1, 2, 3}, {0, 2, 3}, {0, 1}, {0, 1}]),
        id="connected-graph",
    ),
]

submit_cases = [
    pytest.param(
        [
            (0, 2),
            (2, 4),
            (2, 1),
            (3, 1),
            (4, 5),
        ],
        ([0, 2, 5], [{2}, {0, 1, 4}, {4}]),
        marks=pytest.mark.submit,
        id="submit-adjacent-nodes",
    ),
]


@pytest.mark.parametrize(("edges_to_add", "test_nodes"), run_cases + submit_cases)
def test_adjacent_nodes(edges_to_add, test_nodes):
    print("\n---------------------------------")
    graph = Graph()
    for edge in edges_to_add:
        graph.add_edge(edge[0], edge[1])
        print(f"Added edge: {edge}")
    actual = []
    for i, node in enumerate(test_nodes[0]):
        adj_nodes = graph.adjacent_nodes(node)
        actual.append(adj_nodes)
        print(f"Adjacent nodes of {node}:")
        print(f" - Expecting: {test_nodes[1][i]}")
        print(f" - Actual: {adj_nodes}")
    assert actual == test_nodes[1]

run_cases2 = [
    pytest.param(
        [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 5),
        ],
        [6, 7],
        id="two-unconnected",
    ),
    pytest.param(
        [
            (1, 2),
            (1, 3),
        ],
        [0, 4],
        id="unconnected-boundaries",
    ),
]

submit_cases2 = [
    pytest.param(
        [
            (0, 5),
            (7, 0),
        ],
        [1, 2, 3, 4],
        marks=pytest.mark.submit,
        id="four-unconnected",
    )
]


@pytest.mark.parametrize(
    ("edges_to_add", "expected_vertices"), run_cases2 + submit_cases2
)
def test_unconnected_vertices(edges_to_add, expected_vertices):
    print("\n---------------------------------")
    graph = Graph()
    for edge in edges_to_add:
        graph.add_edge(edge[0], edge[1])
        print(f"Added edge: {edge}")
    for node in expected_vertices:
        graph.add_node(node)
        print(f"Added unconnected node: {node}")
    unconnected = graph.unconnected_vertices()
    print(f" - Expecting: {expected_vertices}")
    print(f" - Actual: {unconnected}")
    assert unconnected == expected_vertices
