import string
class Solution:
    def reverseDegree(self, s: str) -> int:
        alphabets = string.ascii_lowercase
        alphabets = alphabets[::-1]

        ans = 0
        for i in range(len(s)):
            ans += (i+1)*(alphabets.index(s[i])+1)
        return ans