"""
211. Design Add and Search Words Data Structure  (Medium)  -  Tries
https://leetcode.com/problems/design-add-and-search-words-data-structure/

The problem: Build a WordDictionary class with addWord(word) and search(word), where the search
word may contain dots, and each dot can stand for any single letter.

TLDR
- Store the words in a trie, exactly like Implement Trie.
- A normal letter follows its one child. A dot has to try every child at that position.
- That branching is why search is a DFS: recurse with the index of the next letter and the current node.

Key learning points
- Brute force keeps a list of words and compares each one letter by letter, which is O(n * m) per search. The trie only explores paths that match so far.
- The dot is the trick. It turns a single walk into a DFS, but only at the positions where a dot appears.
- The search only succeeds if it lands exactly at the end of the word on a node with is_end set. "ba" must not match just because "bad" was added.
- Tries plus DFS come straight back in Word Search II, where the grid does the branching instead of the dots.

Time: O(m) for addWord, O(m) for search without dots, up to O(total letters stored) with many dots
Space: O(total letters stored), plus O(m) recursion depth
"""


class TrieNode:
    def __init__(self):
        self.children = {}  # Maps a letter to the next TrieNode
        self.is_end = False  # True if some added word finishes at this node


#my code
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word):
        node = self.root
        for c in word:
            # Create the path as we go if this letter is new here
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.is_end = True

    def search(self, word):
        return self.dfs(word, 0, self.root)

    def dfs(self, word, index, node):
        # Used up every letter, so it only counts if a word ends right here
        if index == len(word):
            return node.is_end

        c = word[index]
        if c == ".":
            # A dot can be any letter, so try every child until one works
            for child in node.children.values():
                if self.dfs(word, index + 1, child):
                    return True
            return False

        # A normal letter has only one possible path
        if c not in node.children:
            return False
        return self.dfs(word, index + 1, node.children[c])


if __name__ == "__main__":
    # Examples from the LeetCode problem
    word_dictionary = WordDictionary()
    word_dictionary.addWord("bad")
    word_dictionary.addWord("dad")
    word_dictionary.addWord("mad")
    assert word_dictionary.search("pad") is False
    assert word_dictionary.search("bad") is True
    assert word_dictionary.search(".ad") is True
    assert word_dictionary.search("b..") is True
    # My own extra edge cases
    assert word_dictionary.search("ba") is False
    assert word_dictionary.search("...") is True
    assert word_dictionary.search("....") is False
    print("all good")
