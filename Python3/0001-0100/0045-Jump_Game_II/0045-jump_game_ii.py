class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 0
        steps = 1
        curr_end = nums[0]
        farthest = nums[0]      
        for i in range(n-1):
            farthest = max(farthest, i + nums[i])

            if i == curr_end:
                steps += 1
                curr_end = farthest
        return steps
