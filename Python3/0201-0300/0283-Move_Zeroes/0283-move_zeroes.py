class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        last_ind = n-1
        
        i = 0
        while(i < last_ind):
            if nums[i] == 0:
                nums.append(nums.pop(i))
                last_ind -= 1
            else:
                i += 1