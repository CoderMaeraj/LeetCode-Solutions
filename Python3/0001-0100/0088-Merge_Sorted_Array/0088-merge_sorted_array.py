class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        if n == 0:
            return nums1
        
        if m == 0:
            for i in range(n):
                nums1[i] = nums2[i]
            return nums2

        j = 0
        for i in range(m,m+n):
            nums1[i] = nums2[j]
            j+=1
        nums1.sort()
        return nums1
        