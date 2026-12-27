class Solution:
    def reverseVowels(self, s: str) -> str:
        l = 0
        r = len(s) - 1
        vowels = set("aeiouAEIOU")
        li = list(s)
        while(l<r):
            if li[l] not in vowels:
                l += 1
            elif li[r] not in vowels:
                r -= 1
            else:
                li[l],li[r] = li[r],li[l]
                l += 1
                r -= 1
        return ''.join(li)