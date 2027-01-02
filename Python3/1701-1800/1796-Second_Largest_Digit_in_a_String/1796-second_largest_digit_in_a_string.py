class Solution:
    def secondHighest(self, s: str) -> int:
        digits = []
        for c in s:
            if c.isdigit() and not c in digits:
                digits.append(c)

        digits.sort()
        if len(digits) < 2:
            return -1
        if digits[-1] == digits[-2]:
            return -1
        return int(digits[-2])