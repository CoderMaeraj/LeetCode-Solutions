class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        char_hash = {}
        for char in word:
            char_hash[char] = char_hash.get(char,0) + 1

        ans = 0
        for i in range(len(chars)):
            ch = chars[i]
            lim = limits[i]
            ans += min(lim,char_hash.get(ch,0))
        return ans