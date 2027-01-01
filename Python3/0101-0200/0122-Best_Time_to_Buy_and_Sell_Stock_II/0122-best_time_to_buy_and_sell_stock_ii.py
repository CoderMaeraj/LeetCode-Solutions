class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        if n == 1:
            return 0
        mini = prices[0]
        ans = 0
        for price in prices:
            if price < mini:
                mini = price
            else:
                profit = price - mini
                ans += profit
                mini = price
        return ans