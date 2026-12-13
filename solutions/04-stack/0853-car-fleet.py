"""
853. Car Fleet  (Medium)  -  Stack
https://leetcode.com/problems/car-fleet/

The problem: Cars drive along a one-lane road towards a target. A faster car that catches a slower
one ahead cannot pass, so they travel together as one fleet. Return how many fleets reach the target.

TLDR
- Work out how long each car would take to reach the target on its own: (target - position) / speed.
- Go through the cars from closest to the target to furthest away.
- If a car needs more time than the fleet in front of it, it never catches up and starts a new fleet. Otherwise it joins that fleet.

Key learning points
- Simulating the cars step by step is slow and messy. Comparing arrival times avoids any simulation.
- Sorting by position is the trick. Once sorted, a car can only ever be blocked by the fleet directly in front.
- A car that catches up exactly at the target still counts as the same fleet, so the check is strictly greater than.
- The stack holds one arrival time per fleet, like the monotonic stack in Daily Temperatures. Only its size matters, so a single "slowest time so far" variable would also work.

Time: O(n log n) for the sort   Space: O(n) for the pairs and the stack
"""

#my code
class Solution:
    def carFleet(self, target, position, speed):
        # Pair each car's position with its speed so they stay together when sorted
        cars = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])

        # Closest to the target first. Lists sort by their first item, which is the position
        cars.sort(reverse=True)

        fleets = []  # Arrival time of each fleet, from the front of the road backwards

        for car in cars:
            time_needed = (target - car[0]) / car[1]

            # Slower than the fleet ahead, so it never catches up and forms a new fleet
            if len(fleets) == 0 or time_needed > fleets[-1]:
                fleets.append(time_needed)
            # Otherwise it catches up and gets stuck behind that fleet, so nothing changes

        return len(fleets)


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.carFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert s.carFleet(10, [3], [3]) == 1
    assert s.carFleet(100, [0, 2, 4], [4, 2, 1]) == 1
    # My own extra edge cases
    assert s.carFleet(10, [0, 4, 2], [2, 1, 3]) == 1
    assert s.carFleet(10, [6, 8], [3, 2]) == 2
    assert s.carFleet(10, [0, 5], [2, 1]) == 1
    print("all good")
