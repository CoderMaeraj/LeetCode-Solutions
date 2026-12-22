class Solution:
    def isHappy(self, n: int) -> bool:
        nums = [n]
        while (n!=1):
            new_n = sum([int(ch)**2 for ch in str(n)])
            if new_n in nums:
                return False
            else:
                nums.append(new_n)
                n = new_n
        return True