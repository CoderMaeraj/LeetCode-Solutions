class Solution:
    def findBin(self, n:int) -> str:
        s = ""
        while not(n<1):
            s += str(n%2)
            n = n//2
        return s
    def countBits(self, n: int) -> list[int]:
        ans = []
        for i in range(n+1):
            binary = self.findBin(i)
            ans.append(sum([int(char) for char in binary if char=="1"]))
        return ans