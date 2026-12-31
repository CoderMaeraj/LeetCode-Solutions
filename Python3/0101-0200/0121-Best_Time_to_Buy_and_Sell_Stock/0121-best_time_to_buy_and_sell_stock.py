class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        mini = prices[0]
        for price in prices:
            profit = price - mini
            if profit > max_profit:
                max_profit = profit
            elif price < mini:
                mini = price
        return max_profit