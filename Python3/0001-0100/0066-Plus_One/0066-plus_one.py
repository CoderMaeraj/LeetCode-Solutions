class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:

        if digits[-1] < 9 :
            digits[-1] += 1
            return digits
        
        n = len(digits)
        carry = 1
        for i in range(-1,-1*n-1,-1):
            if carry == 1 and digits[i] == 9:
                digits[i] = 0
                carry = 1
            elif carry == 1:
                digits[i] += 1
                carry = 0
            else:
                pass
        if carry == 1:
            digits.insert(0,carry)
        return digits
            