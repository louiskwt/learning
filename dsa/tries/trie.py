from typing import Any


class Trie:
    def advanced_find_matches(
        self, document: str, variations: dict[str, str]
    ) -> set[str]:
        matches = set()
        for i in range(0, len(document)):
            current_level = self.root
            for j in range(i, len(document)):
                char_to_use = document[j]

                if char_to_use in variations:
                    char_to_use = variations[char_to_use]

                if char_to_use not in current_level:
                    break

                current_level = current_level[char_to_use]

                if self.end_symbol in current_level:
                    matches.add(document[i:j + 1])
        return matches


    def longest_common_prefix(self) -> str:
        if not self.root:
            return ""
        else:
            current = self.root
            prefix = ""
            while True:
                children = []
                for key in current.keys():
                    if key is not self.end_symbol:
                        children.append(key)
                if self.end_symbol in current or len(children) != 1:
                    break
                child = children[0]
                prefix = prefix + child
                current = current[child]
            return prefix


    def add(self, word: str) -> None:
        current_level = self.root
        for c in word:
            if c not in current_level:
                current_level[c] = {}
            current_level = current_level[c]
        current_level[self.end_symbol] = True


    def exists(self, word: str) -> bool:
        current_level = self.root
        for c in word:
            if c not in current_level:
                return False
            current_level = current_level[c]
        return self.end_symbol in current_level

    def search_level(
        self, current_level: dict[str, Any], current_prefix: str, words: list[str]
    ) -> list[str]:
        if current_level is True:
            return words
        if self.end_symbol in current_level:
            words.append(current_prefix)

        for c in sorted(current_level.keys()):
            extended_prefix = current_prefix + c
            words = self.search_level(current_level[c], extended_prefix, words)

        return words

    def words_with_prefix(self, prefix: str) -> list[str]:
        current_level = self.root

        for c in prefix:
            if c not in current_level:
                return []
            current_level = current_level[c]

        return self.search_level(current_level, prefix, [])

    # Big O: O(n * m) where n is the length of document and m is the depth of trie
    def find_matches(self, document: str) -> set[str]:
        matches = set()
        for i in range(0, len(document)):
            current_level = self.root
            for j in range(i, len(document)):
                if document[j] not in current_level:
                    break
                current_level = current_level[document[j]]

                if self.end_symbol in current_level:
                    matches.add(document[i:j + 1])
        return matches

    # don't touch below this line

    def __init__(self) -> None:
        self.root: dict[str, Any] = {}
        self.end_symbol = "*"
