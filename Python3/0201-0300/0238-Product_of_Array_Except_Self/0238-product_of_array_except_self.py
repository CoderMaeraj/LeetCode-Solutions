class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        products = [1]*n

        prefix = {}
        prefix[0] = 1
        for i in range(1,n):
            prefix[i] = prefix[i-1]*nums[i-1]
        
        suffix = {}
        suffix[n-1] = 1
        for j in range(n-2,-1,-1):
            suffix[j] = suffix[j+1]*nums[j+1]
        
        for i in range(n):
            products[i] = prefix[i] * suffix[i]
        
        return products