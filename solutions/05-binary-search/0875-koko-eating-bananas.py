"""
875. Koko Eating Bananas  (Medium)  -  Binary Search
https://leetcode.com/problems/koko-eating-bananas/

The problem: Koko picks one eating speed k (bananas per hour) and eats from a single pile each hour,
even if that pile runs out early. Return the smallest whole number k that clears every pile within h hours.

TLDR
- I binary search on the answer itself. The speed must be between 1 and the biggest pile.
- For a given speed, a pile takes pile / k hours rounded up. Add these up and compare with h.
- If the speed is fast enough, record it and try slower. If not, go faster.

Key learning points
- Brute force tries every speed from 1 upwards, which is O(n * max(piles)). That is too slow when piles are huge.
- The trick is that the check is monotonic: if speed k works, every faster speed works too. That is all binary search needs.
- Going faster than the biggest pile is pointless, because each pile already takes the minimum of one hour.
- Rounding up with (pile + k - 1) // k avoids floats. math.ceil(pile / k) also works here.
- "Smallest value that passes a check" is a pattern to remember. Split Array Largest Sum and Capacity To Ship Packages reuse it.

Time: O(n log m) where m is the biggest pile   Space: O(1)
"""


#my code
class Solution:
    def minEatingSpeed(self, piles, h):
        # The slowest possible speed is 1, the fastest useful speed is the biggest pile
        left = 1
        right = max(piles)
        # The biggest pile always works, since h is at least the number of piles
        best_speed = right

        while left <= right:
            speed = (left + right) // 2

            # Work out how long Koko takes at this speed
            hours_needed = 0
            for pile in piles:
                # Round up, because a leftover bit of a pile still costs a full hour
                hours_needed += (pile + speed - 1) // speed

            if hours_needed <= h:
                # This speed works, so save it and see if a slower one does too
                best_speed = speed
                right = speed - 1
            else:
                # Too slow, so every speed below this one fails as well
                left = speed + 1

        return best_speed


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    # My own extra edge cases
    assert s.minEatingSpeed([1], 1) == 1
    assert s.minEatingSpeed([5], 100) == 1
    assert s.minEatingSpeed([1000000000], 2) == 500000000
    print("all good")
