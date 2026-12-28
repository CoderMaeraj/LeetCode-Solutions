class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        
        diff = [0]*(n+1)
        for i in range(n):
            if lights[i] != 0:
                left = max(0,i-lights[i])
                right = min(n-1,i+lights[i])
                diff[left] += 1
                diff[right+1] -= 1

        lit = [0] * n
        coverage = 0
        for i in range(n):
            coverage += diff[i]
            lit[i] = 1 if coverage > 0 else 0

        count = 0
        i = 0
        while(i<n):
            if lit[i] == 0:
                count += 1
                i += 3
            else:
                i += 1 
        return count
