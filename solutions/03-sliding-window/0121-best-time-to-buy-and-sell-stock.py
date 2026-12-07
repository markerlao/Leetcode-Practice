"""
121. Best Time to Buy and Sell Stock  (Easy)  -  Sliding Window
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

The problem: I get a list of stock prices, one per day. I can buy once and sell once on a later
day, and I need the biggest profit possible, or 0 if every trade would lose money.

TLDR
- The best sale on any day is today's price minus the cheapest price before today.
- Walk through the prices once, tracking the lowest price so far and the best profit so far.
- If today's price is a new low, it becomes the buy day. Otherwise, check the profit from selling today.

Key learning points
- Brute force tries every buy and sell pair with two loops, which is O(n^2).
- This is a sliding window where the left side is the buy day and only moves when a lower price shows up.
- If prices only go down, the profit never rises above 0, so the answer is 0. No special case needed.
- Tracking "the best thing seen so far" in one pass comes back in Maximum Subarray (Kadane's) and the other stock problems.

Time: O(n)   Space: O(1)
"""

#my code
class Solution:
    def maxProfit(self, prices):
        lowest_price = prices[0]  # Cheapest day to buy so far
        best_profit = 0  # Not trading at all gives 0

        for i in range(1, len(prices)):
            price = prices[i]
            # A cheaper day to buy, so move the buy day here
            if price < lowest_price:
                lowest_price = price
            else:
                # Selling today after buying at the lowest price so far
                profit = price - lowest_price
                if profit > best_profit:
                    best_profit = profit

        return best_profit


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert s.maxProfit([7, 6, 4, 3, 1]) == 0
    # My own extra edge cases
    assert s.maxProfit([5]) == 0
    assert s.maxProfit([2, 4, 1, 3]) == 2
    assert s.maxProfit([3, 8, 1, 2]) == 5
    print("all good")
