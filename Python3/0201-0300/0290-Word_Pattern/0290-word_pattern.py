class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s_li = s.split(" ")
        hashi = {}
        if len(s_li) != len(pattern):
            return False
        for i in range(len(s_li)):
            if hashi.get(pattern[i],0):
                if hashi[pattern[i]] == s_li[i]:
                    pass
                else:
                    return False
            else:
                if s_li[i] in hashi.values():
                    return False
                hashi[pattern[i]] = s_li[i]
        return True