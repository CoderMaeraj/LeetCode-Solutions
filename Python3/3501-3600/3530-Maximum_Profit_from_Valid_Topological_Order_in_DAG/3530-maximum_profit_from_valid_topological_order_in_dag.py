import numpy as np
from typing import List
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0]*n
        for (i,j) in edges:
            prereq[j] |= (1 << i)
        
        total_masks = 1<<n

        dp = [float('-inf')]*total_masks
        dp[0] = 0

        for mask in range(total_masks):
            if dp[mask] == float("-inf"):
                continue
            position = mask.bit_count() + 1

            for node in range(n):
                bit = 1 << node
                if mask & bit:
                    continue
                if (mask & prereq[node]) != prereq[node]:
                    continue

                new_mask = mask | bit

                new_profit = dp[mask] + score[node] * position

                dp[new_mask] = max(dp[new_mask], new_profit)

        return dp[total_masks - 1]
