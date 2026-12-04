"""
125. Valid Palindrome  (Easy)  -  Two Pointers
https://leetcode.com/problems/valid-palindrome/

The problem: Given a string, decide whether it reads the same forwards and backwards once I
ignore case and throw away everything that isn't a letter or a digit.

TLDR
- Put one pointer at the start and one at the end, and walk them towards each other.
- Skip any character that isn't a letter or digit, then compare the two characters in lowercase.
- One mismatch means False. If the pointers meet without a mismatch, it's a palindrome.

Key learning points
- The easy version builds a cleaned lowercase string and compares it with its reverse. That works, but it costs O(n) extra space.
- Two pointers moving inwards check the same thing in place with O(1) space.
- The skipping loops need their own left < right check, otherwise a string full of punctuation runs a pointer off the end.
- An empty or all-punctuation string counts as a palindrome. The inward two pointer pattern comes back in Two Sum II, 3Sum and Container With Most Water.

Time: O(n)   Space: O(1)
"""

#my code
class Solution:
    def isPalindrome(self, s):
        left = 0
        right = len(s) - 1

        while left < right:
            # Skip anything that isn't a letter or digit on the left
            while left < right and not s[left].isalnum():
                left += 1
            # Same on the right
            while left < right and not s[right].isalnum():
                right -= 1

            # Case doesn't matter, so compare in lowercase
            if s[left].lower() != s[right].lower():
                return False

            # This pair matched, so move both pointers inwards
            left += 1
            right -= 1

        # The pointers met without finding a mismatch
        return True


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.isPalindrome("A man, a plan, a canal: Panama") is True
    assert sol.isPalindrome("race a car") is False
    assert sol.isPalindrome(" ") is True
    # My own extra edge cases
    assert sol.isPalindrome(".,!?") is True
    assert sol.isPalindrome("0P") is False
    assert sol.isPalindrome("No 'x' in Nixon") is True
    print("all good")
