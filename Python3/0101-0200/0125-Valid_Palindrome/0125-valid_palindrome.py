import string
class Solution:
    def clean_text(self,s:str):
        puncts = string.punctuation
        puncts += (" ")
        s = s.lower()
        s = ''.join([c for c in s if c not in puncts])
        return s


    def isPalindrome(self, s: str) -> bool:
        s = self.clean_text(s)
        return s == s[::-1]