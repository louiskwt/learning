import json

import pytest
from trie import Trie

run_cases = [
    pytest.param(
        ["dev", "devops", "devs"],
        {
            "d": {
                "e": {
                    "v": {"*": True, "o": {"p": {"s": {"*": True}}}, "s": {"*": True}}
                }
            }
        },
        id="dev-words",
    ),
    pytest.param(
        ["qa", "qaops", "qam"],
        {
            "q": {
                "a": {"*": True, "o": {"p": {"s": {"*": True}}}, "m": {"*": True}},
            }
        },
        id="qa-words",
    ),
]

submit_cases = [
    pytest.param(
        ["pm", "po", "pojo", "pope", "cs", "ce", "ceo", "cfo"],
        {
            "p": {
                "m": {"*": True},
                "o": {"*": True, "j": {"o": {"*": True}}, "p": {"e": {"*": True}}},
            },
            "c": {
                "s": {"*": True},
                "e": {"*": True, "o": {"*": True}},
                "f": {"o": {"*": True}},
            },
        },
        marks=pytest.mark.submit,
        id="multiple-prefixes",
    ),
]


@pytest.mark.parametrize(("words", "expected_trie"), run_cases + submit_cases)
def test_trie_add(words, expected_trie):
    print("\n---------------------------------")
    print("Inputs:")
    print(f" * Words: {words}")
    print(" * Expected trie:")
    print(json.dumps(expected_trie, sort_keys=True, indent=2))
    trie = Trie()
    for word in words:
        trie.add(word)
        print(f"Adding {word}...")
    print("Actual Trie:")
    print(json.dumps(trie.root, sort_keys=True, indent=2))
    assert trie.root == expected_trie


run_cases2 = [
    pytest.param(
        ["dev", "devops", "devs", "designer"], "devops", True, id="existing-word"
    ),
    pytest.param(["manager", "qa", "dev", "intern"], "ceo", False, id="missing-word"),
    pytest.param(
        ["engineer", "developer", "janitor"],
        "dev",
        False,
        id="prefix-is-not-word",
    ),
]

submit_cases2 = [
    pytest.param(
        ["dev", "developer", "devops", "manager"],
        "hr",
        False,
        marks=pytest.mark.submit,
        id="missing-submit-word",
    ),
    pytest.param(
        ["qa", "qaops", "qam"],
        "qaops",
        True,
        marks=pytest.mark.submit,
        id="existing-submit-word",
    ),
]


@pytest.mark.parametrize(
    ("words", "word_to_check", "expected_output"), run_cases2 + submit_cases2
)
def test_trie_exists(words, word_to_check, expected_output):
    print("\n---------------------------------")
    trie = Trie()
    for word in words:
        trie.add(word)
    print("Trie:")
    print(json.dumps(trie.root, sort_keys=True, indent=2))
    print(f'Checking if "{word_to_check}" exists:')
    print(f"Expected: {expected_output}")
    actual = trie.exists(word_to_check)
    print(f"Actual:   {actual}")
    assert actual == expected_output


run_cases3 = [
    pytest.param(
        ["dev", "devops", "designer", "director"],
        "de",
        ["dev", "devops", "designer"],
        id="matching-prefix",
    ),
    pytest.param(["manager", "intern"], "z", [], id="no-matches"),
    pytest.param(
        ["cto", "cfo", "coo", "ceo"],
        "c",
        ["cto", "cfo", "coo", "ceo"],
        id="all-match",
    ),
]

submit_cases3 = [
    pytest.param(
        ["developer", "designer", "devops", "director"],
        "de",
        ["developer", "designer", "devops"],
        marks=pytest.mark.submit,
        id="partial-match",
    ),
]


@pytest.mark.parametrize(
    ("words", "prefix", "expected_matches"), run_cases3 + submit_cases3
)
def test_words_with_prefix(words, prefix, expected_matches):
    print("\n---------------------------------")
    print("Trie:")
    trie = Trie()
    for word in words:
        trie.add(word)
    print(json.dumps(trie.root, sort_keys=True, indent=2))
    print(f'Words with prefix: "{prefix}":')
    print(f"Expected: {sorted(expected_matches)}")
    actual = trie.words_with_prefix(prefix)
    print(f"Actual:   {actual}")
    assert actual == sorted(expected_matches)


run_cases4 = [
    pytest.param(
        ["synergy", "alignment", "leverage", "bandwidth"],
        "Let's leverage our synergy to realign our bandwidth",
        ["synergy", "leverage", "bandwidth"],
        id="business-terms",
    ),
    pytest.param(
        ["circle", "back", "touch", "base"],
        "Let's circle back to touch base",
        ["circle", "back", "touch", "base"],
        id="all-terms",
    ),
    pytest.param(
        ["align", "synergy"],
        "We need to realign our priorities.",
        ["align"],
        id="embedded-substring",
    ),
]

submit_cases4 = [
    pytest.param(
        ["pivot", "innovate", "scalable", "proactive"],
        "We need to pivot and innovate for truly scalable solutions",
        ["pivot", "innovate", "scalable"],
        marks=pytest.mark.submit,
        id="partial-terms",
    ),
]


@pytest.mark.parametrize(
    ("words", "document", "expected_matches"), run_cases4 + submit_cases4
)
def test_find_matches(words, document, expected_matches):
    print("\n---------------------------------")
    print("Trie:")
    trie = Trie()
    for word in words:
        trie.add(word)
    print(json.dumps(trie.root, sort_keys=True, indent=2))
    print(f"Expected matches: {sorted(expected_matches)}")
    actual = sorted(trie.find_matches(document))
    print(f"Actual matches: {actual}")
    assert actual == sorted(expected_matches)


run_cases5 = [
    pytest.param(["Jerry", "Jess", "Jeremy"], "Je", id="names"),
    pytest.param(["manifesto", "mantra", "management"], "man", id="man-prefix"),
]

submit_cases5 = [
    pytest.param([], "", marks=pytest.mark.submit, id="empty-trie"),
    pytest.param(
        ["Cush", "Rod", "Laurel"],
        "",
        marks=pytest.mark.submit,
        id="no-common-prefix",
    ),
    pytest.param(["money"], "money", marks=pytest.mark.submit, id="single-word"),
    pytest.param(
        ["dogma", "dog", "dogmatic"],
        "dog",
        marks=pytest.mark.submit,
        id="complete-word-prefix",
    ),
    pytest.param(
        ["contract", "conduit", "connection"],
        "con",
        marks=pytest.mark.submit,
        id="con-prefix",
    ),
]


@pytest.mark.parametrize(("words", "expected_prefix"), run_cases5 + submit_cases5)
def test_longest_common_prefix(words, expected_prefix):
    print("\n---------------------------------")
    print("Trie:")
    trie = Trie()
    for word in words:
        trie.add(word)
    print(json.dumps(trie.root, sort_keys=True, indent=2))
    print(f'Expected: "{expected_prefix}"')
    actual = trie.longest_common_prefix()
    print(f'Actual: "{actual}"')
    assert actual == expected_prefix

run_cases6 = [
    pytest.param(
        [
            "darnit",
            "nope",
            "bad",
        ],
        "This is a d@rn1t test with b@d words!",
        {
            "@": "a",
            "1": "i",
            "4": "a",
            "!": "i",
        },
        [
            "b@d",
            "d@rn1t",
        ],
        id="multiple-variations",
    ),
    pytest.param(
        [
            "darn",
            "shoot",
            "gosh",
        ],
        "h3ck this fudg!ng thing",
        {
            "@": "a",
            "3": "e",
        },
        [],
        id="no-matches",
    ),
    pytest.param(
        [
            "dang",
            "darn",
            "heck",
            "gosh",
        ],
        "d@ng it to h3ck",
        {
            "@": "a",
            "3": "e",
        },
        ["d@ng", "h3ck"],
        id="two-matches",
    ),
]

submit_cases6 = [
    pytest.param(
        [
            "darn",
            "shoot",
            "fudging",
        ],
        "sh00t, I hate this fudg!ng assignment",
        {
            "@": "a",
            "3": "e",
            "0": "o",
            "!": "i",
        },
        ["sh00t", "fudg!ng"],
        marks=pytest.mark.submit,
        id="submit-variations",
    ),
]


@pytest.mark.parametrize(
    ("words", "document", "variations", "expected_matches"),
    run_cases6 + submit_cases6,
)
def test_advanced_find_matches(words, document, variations, expected_matches):
    print("\n---------------------------------")
    print("Document:")
    print(document)
    print(f"Variations: {variations}")
    print(f"Expected matches: {sorted(expected_matches)}")
    trie = Trie()
    for word in words:
        trie.add(word)
    actual = sorted(trie.advanced_find_matches(document, variations))
    print(f"Actual matches: {actual}")
    assert actual == sorted(expected_matches)