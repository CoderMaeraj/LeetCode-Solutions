class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hashi = {}
        for elem in arr:
            if elem in hashi.keys():
                hashi[elem] += 1
            else:
                hashi[elem] = 1

        n = 0
        for (key,value) in hashi.items():
            if value == 1:
                n+=1
                if n == k:
                    return key
        return ""