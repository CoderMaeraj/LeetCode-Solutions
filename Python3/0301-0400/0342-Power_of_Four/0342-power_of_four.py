class Solution:
    def isPowerOfFour(self, n: int) -> bool:

        return bool(n>0 and (n.bit_length() & 1) and (n&(n-1)==0))
