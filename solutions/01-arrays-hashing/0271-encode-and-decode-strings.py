"""
271. Encode and Decode Strings  (Medium)  -  Arrays & Hashing
https://leetcode.com/problems/encode-and-decode-strings/
Premium on LeetCode. Free version: https://neetcode.io/problems/string-encode-and-decode

The problem: Design an encode function that turns a list of strings into one single string, and a
decode function that turns that string back into the exact original list. The strings can contain
any character, so no delimiter is safe on its own.

TLDR
- Before each string, write its length followed by a "#", e.g. ["Hello", "World"] becomes "5#Hello5#World".
- To decode, read digits up to the "#" to get the length, then take exactly that many characters.
- Because I know the length, a "#" or a digit inside a string never confuses the decoder.

Key learning points
- Joining with a plain delimiter like "," breaks as soon as a string contains a ",". Escaping works but is fiddly.
- Length prefixing is the trick. It's how real network protocols send messages of unknown content.
- The length can have more than one digit (e.g. "12#..."), so I read until the "#", not just one character.
- Empty strings and an empty list must survive the round trip: "" encodes to "0#", and [] encodes to "".

Time: O(n) for both, where n is the total number of characters   Space: O(n) for the output
"""

#my code
class Codec:
    def encode(self, strs):
        # Build the pieces in a list, then join once at the end
        # Adding to a string in a loop copies it every time, which can be O(n^2)
        parts = []
        for word in strs:
            parts.append(str(len(word)))
            parts.append("#")
            parts.append(word)
        return "".join(parts)

    def decode(self, s):
        result = []
        i = 0  # Start of the next length prefix

        while i < len(s):
            # Walk forward to the "#" that ends the length
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])

            # The word starts right after the "#" and is exactly length characters long
            start = j + 1
            result.append(s[start:start + length])

            # Jump past this word to the next length prefix
            i = start + length

        return result


if __name__ == "__main__":
    codec = Codec()
    # Examples from the LeetCode problem
    assert codec.decode(codec.encode(["Hello", "World"])) == ["Hello", "World"]
    assert codec.decode(codec.encode([""])) == [""]
    # My own extra edge cases
    assert codec.decode(codec.encode([])) == []
    assert codec.decode(codec.encode(["3#ab", "#", "", "a" * 12])) == ["3#ab", "#", "", "a" * 12]
    assert codec.encode(["Hello", "World"]) == "5#Hello5#World"
    print("all good")
