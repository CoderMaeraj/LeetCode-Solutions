class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        fe = edges[0]
        se = edges[1]
        return fe[0] if fe[0] in se else fe[1]