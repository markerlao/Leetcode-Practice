"""
208. Implement Trie (Prefix Tree)  (Medium)  -  Tries
https://leetcode.com/problems/implement-trie-prefix-tree/

The problem: Build a trie class with insert(word), search(word), which checks whether that exact
word was inserted, and startsWith(prefix), which checks whether any inserted word begins with prefix.

TLDR
- Each node holds a dict of child letters and a flag saying "a word ends here".
- Insert walks down letter by letter, creating missing children along the way, then sets the flag on the last node.
- Search and startsWith walk the same path. Search also needs the end flag. startsWith only needs the path to exist.

Key learning points
- Brute force keeps a list of words and scans all of them for every prefix query, which is O(n * m). The trie answers in O(m) no matter how many words are stored.
- The end-of-word flag is the whole difference between search and startsWith. Without it, "app" would count as a word just because "apple" was inserted.
- Both search functions share one walk, so I wrote a helper that returns the node at the end of the path, or None if the path breaks.
- This exact structure is reused in Design Add and Search Words and Word Search II.

Time: O(m) per operation, where m is the word length   Space: O(total letters inserted)
"""


class TrieNode:
    def __init__(self):
        self.children = {}  # Maps a letter to the next TrieNode
        self.is_end = False  # True if some inserted word finishes at this node


#my code
class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for c in word:
            # Create the path as we go if this letter is new here
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        # Mark the last letter so search knows a full word stops here
        node.is_end = True

    def find_node(self, text):
        # Follow text down the trie. Return the last node, or None if the path breaks.
        node = self.root
        for c in text:
            if c not in node.children:
                return None
            node = node.children[c]
        return node

    def search(self, word):
        node = self.find_node(word)
        # The path must exist and a word must actually end here
        if node is None:
            return False
        return node.is_end

    def startsWith(self, prefix):
        # Any word down this path counts, so the path existing is enough
        return self.find_node(prefix) is not None


if __name__ == "__main__":
    # Examples from the LeetCode problem
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") is True
    assert trie.search("app") is False
    assert trie.startsWith("app") is True
    trie.insert("app")
    assert trie.search("app") is True
    # My own extra edge cases
    other = Trie()
    assert other.search("a") is False
    assert other.startsWith("a") is False
    other.insert("a")
    assert other.search("a") is True
    assert other.startsWith("ab") is False
    print("all good")
