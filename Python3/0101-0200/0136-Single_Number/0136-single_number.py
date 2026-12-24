class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        hashi = {}

        for num in nums:
            if hashi.get(num,0):
                hashi[num] += 1
            else:
                hashi[num] = 1

        for key in hashi.keys():
            if hashi[key] == 1:
                return key