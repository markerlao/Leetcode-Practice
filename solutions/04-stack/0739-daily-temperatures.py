"""
739. Daily Temperatures  (Medium)  -  Stack
https://leetcode.com/problems/daily-temperatures/

The problem: Given a list of daily temperatures, return a list where each entry says how many days
I have to wait after that day to get a warmer one. If no warmer day ever comes, the entry is 0.

TLDR
- Keep a stack of the indices of days still waiting for a warmer day.
- The stack's temperatures are always decreasing from bottom to top, so it is a monotonic stack.
- When today is warmer than the day on top, that day's wait is over. Pop it and record today's index minus its index.

Key learning points
- Brute force scans forward from every day until it finds a warmer one, which is O(n^2) on a falling sequence.
- The monotonic stack is the trick. Each index is pushed once and popped once, so the whole thing is O(n).
- Store indices, not temperatures. The index gives both the temperature and the distance in days.
- Days left on the stack at the end never got a warmer day, so they stay 0. Car Fleet and Largest Rectangle in Histogram use the same stack.

Time: O(n)   Space: O(n) for the stack in the worst case (temperatures only falling)
"""

#my code
class Solution:
    def dailyTemperatures(self, temperatures):
        # Every day starts at 0, which is the answer if no warmer day comes
        answer = []
        for i in range(len(temperatures)):
            answer.append(0)

        waiting = []  # Indices of days still waiting for a warmer day, temperatures falling

        for today in range(len(temperatures)):
            # Today settles every colder day sitting on top of the stack
            while len(waiting) > 0 and temperatures[today] > temperatures[waiting[-1]]:
                past_day = waiting.pop()
                answer[past_day] = today - past_day

            # Today now waits for its own warmer day
            waiting.append(today)

        return answer


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert s.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert s.dailyTemperatures([30, 60, 90]) == [1, 1, 0]
    # My own extra edge cases
    assert s.dailyTemperatures([50]) == [0]
    assert s.dailyTemperatures([70, 70, 70]) == [0, 0, 0]
    assert s.dailyTemperatures([90, 80, 70, 100]) == [3, 2, 1, 0]
    print("all good")
