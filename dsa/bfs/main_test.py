import pytest
from main import Graph

run_cases = [
    pytest.param(
        [
            ("New York", "London"),
            ("New York", "Cairo"),
            ("New York", "Tokyo"),
            ("London", "Dubai"),
        ],
        "New York",
        ["New York", "Cairo", "London", "Tokyo", "Dubai"],
        id="five-cities",
    ),
]

submit_cases = [
    pytest.param(
        [
            ("New York", "London"),
            ("New York", "Cairo"),
            ("New York", "Tokyo"),
            ("London", "Dubai"),
            ("Cairo", "Kyiv"),
            ("Cairo", "Madrid"),
            ("London", "Madrid"),
            ("Buenos Aires", "New York"),
            ("Tokyo", "Buenos Aires"),
            ("Kyiv", "San Francisco"),
        ],
        "New York",
        [
            "New York",
            "Buenos Aires",
            "Cairo",
            "London",
            "Tokyo",
            "Kyiv",
            "Madrid",
            "Dubai",
            "San Francisco",
        ],
        marks=pytest.mark.submit,
        id="nine-cities",
    ),
]


@pytest.mark.parametrize(
    ("edges_to_add", "starting_at", "expected_visited"),
    run_cases + submit_cases,
)
def test_breadth_first_search(edges_to_add, starting_at, expected_visited):
    print("\n---------------------------------")
    graph = Graph()
    for edge in edges_to_add:
        graph.add_edge(edge[0], edge[1])
        print(f"Added edge: {edge}")
    visited = graph.breadth_first_search(starting_at)
    for i, vertex in enumerate(visited):
        print(f"Visiting:  {vertex}")
        print(f"Expected:  {expected_visited[i]}")
    assert visited == expected_visited
