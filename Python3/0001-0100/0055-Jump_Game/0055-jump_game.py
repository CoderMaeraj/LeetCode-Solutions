class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        if n == 1:
            return True
        max_reach = nums[0]
        for i in range(n):
            if i > max_reach:
                return False
            max_reach = max(max_reach,i + nums[i])
        return True