class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        n = len(nums)
        last_ind = n-1
        count = 0
        i = 0
        while(i<n):
            if i > last_ind:
                break
            if nums[i] == val:
                count += 1
                j = i
                i-=1
                while(j < last_ind and j < n-1):
                    nums[j],nums[j+1] = nums[j+1],nums[j]
                    j += 1
                last_ind -= 1
            i+=1
        return int(n-count)