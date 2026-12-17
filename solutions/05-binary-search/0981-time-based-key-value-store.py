"""
981. Time Based Key-Value Store  (Medium)  -  Binary Search
https://leetcode.com/problems/time-based-key-value-store/

The problem: Design a store that keeps every value a key has had, along with the time it was set.
get(key, timestamp) returns the latest value set at or before that time, or "" if there is none.

TLDR
- Use a hashmap of key -> list of [timestamp, value] pairs.
- The set calls always come with increasing timestamps, so each list is already sorted. I only need to append.
- For get, binary search the list for the last timestamp that is <= the one I was given.

Key learning points
- Brute force scans every pair saved for the key, which makes get O(n). Binary search brings it down to O(log n).
- The sorted order is easy to miss. It comes from the constraint that timestamps strictly increase, so I should always read the constraints.
- This is "find the last one that fits", not "find an exact match". When a pair fits, I save its value and keep looking to the right.
- If the key is missing, or every timestamp is too late, the answer stays as "".
- Python's bisect module can do this search, but I should know how to write it by hand. Saving the best answer so far is the same idea as Koko Eating Bananas.

Time: O(1) for set, O(log n) for get   Space: O(n) for all the saved pairs
"""


#my code
class TimeMap:
    def __init__(self):
        self.store = {}  # Maps each key to its list of [timestamp, value] pairs

    def set(self, key, value, timestamp):
        if key not in self.store:
            self.store[key] = []
        # Timestamps only go up, so appending keeps the list sorted
        self.store[key].append([timestamp, value])

    def get(self, key, timestamp):
        # This key was never set
        if key not in self.store:
            return ""

        pairs = self.store[key]
        result = ""  # Stays empty if every saved timestamp is too late
        left = 0
        right = len(pairs) - 1

        while left <= right:
            mid = (left + right) // 2

            if pairs[mid][0] <= timestamp:
                # This pair fits, so save it, then look right for a later one
                result = pairs[mid][1]
                left = mid + 1
            else:
                # This pair was set too late, so only earlier ones can fit
                right = mid - 1

        return result


if __name__ == "__main__":
    # Examples from the LeetCode problem
    time_map = TimeMap()
    time_map.set("foo", "bar", 1)
    assert time_map.get("foo", 1) == "bar"
    assert time_map.get("foo", 3) == "bar"
    time_map.set("foo", "bar2", 4)
    assert time_map.get("foo", 4) == "bar2"
    assert time_map.get("foo", 5) == "bar2"
    # My own extra edge cases
    assert time_map.get("missing", 1) == ""
    late = TimeMap()
    late.set("a", "first", 5)
    late.set("a", "second", 10)
    late.set("a", "third", 15)
    assert late.get("a", 4) == ""
    assert late.get("a", 14) == "second"
    print("all good")
