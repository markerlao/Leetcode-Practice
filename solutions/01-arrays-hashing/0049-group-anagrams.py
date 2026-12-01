"""
49. Group Anagrams  (Medium)  -  Arrays & Hashing
https://leetcode.com/problems/group-anagrams/

The problem: Given a list of strings, put the words that are anagrams of each other into the same
group. The groups and the words inside them can come back in any order.

TLDR
- Anagrams share the same letter counts, so the counts can act as a label for the group.
- Build a 26-slot count for each word, turn it into a tuple, and use it as a dict key.
- Every word with the same key goes into the same list. The dict's values are the answer.

Key learning points
- Brute force compares every pair of words with Valid Anagram, which is O(n^2 * k).
- Using the sorted word as the key also works and is easier to write, but costs O(k log k) per word.
- Lists can't be dict keys because they can change, so I convert the count list to a tuple first.
- The empty string is a valid word. Its key is all zeros, so it still gets its own group.
- "Find a key that is the same for everything in a group" comes back in problems like Group Shifted Strings.

Time: O(n * k) where k is the longest word   Space: O(n * k)
"""

#my code
class Solution:
    def groupAnagrams(self, strs):
        groups = {}  # Maps a letter-count key to the list of words with those counts

        for word in strs:
            # Count each letter a-z in its own slot
            count = [0] * 26
            for c in word:
                count[ord(c) - ord("a")] += 1

            # Lists can't be dict keys, so turn the counts into a tuple
            key = tuple(count)
            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]

        # Each value in the dict is one group of anagrams
        result = []
        for key in groups:
            result.append(groups[key])
        return result


def normalise(groups):
    # The order doesn't matter, so sort inside each group and then sort the groups
    sorted_groups = []
    for group in groups:
        sorted_groups.append(sorted(group))
    return sorted(sorted_groups)


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert normalise(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == normalise(
        [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
    )
    assert normalise(sol.groupAnagrams([""])) == [[""]]
    assert normalise(sol.groupAnagrams(["a"])) == [["a"]]
    # My own extra edge cases
    assert normalise(sol.groupAnagrams(["ab", "ba", "abb"])) == normalise([["ab", "ba"], ["abb"]])
    assert normalise(sol.groupAnagrams(["", ""])) == [["", ""]]
    print("all good")
