"""
347. Top K Frequent Elements  (Medium)  -  Arrays & Hashing
https://leetcode.com/problems/top-k-frequent-elements/

The problem: Given a list of numbers and a number k, return the k values that appear most often.
The answer is guaranteed to be unique, and it can be in any order.

TLDR
- First count how often each number appears with a dict.
- A count can never be bigger than len(nums), so I make buckets where bucket[c] holds every number seen c times.
- Walk the buckets from the highest count down and collect numbers until I have k.

Key learning points
- Sorting the numbers by count works but is O(n log n). The follow-up asks for better than that.
- A min-heap of size k (heapq) gives O(n log k). It's a good fallback and comes back in Kth Largest Element.
- Bucket sort is the trick here: the counts are bounded by n, so indexing by count avoids sorting completely.
- collections.Counter(nums).most_common(k) is the one-line version, but it sorts under the hood.

Time: O(n)   Space: O(n)
"""

#my code
class Solution:
    def topKFrequent(self, nums, k):
        # Count how many times each number appears
        count = {}
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        # buckets[c] holds every number that appears exactly c times
        # A count is at most len(nums), so len(nums) + 1 buckets is enough
        buckets = []
        for i in range(len(nums) + 1):
            buckets.append([])
        for num in count:
            buckets[count[num]].append(num)

        # Go from the highest count down, so the most frequent numbers come first
        result = []
        for c in range(len(buckets) - 1, 0, -1):
            for num in buckets[c]:
                result.append(num)
                if len(result) == k:
                    return result

        return result  # Only reached if k is bigger than the number of distinct values


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sorted(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sorted(sol.topKFrequent([1], 1)) == [1]
    assert sorted(sol.topKFrequent([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2)) == [1, 2]
    # My own extra edge cases
    assert sorted(sol.topKFrequent([-1, -1, 4, 4, 4, 7], 2)) == [-1, 4]
    assert sorted(sol.topKFrequent([5, 6, 7], 3)) == [5, 6, 7]
    print("all good")
