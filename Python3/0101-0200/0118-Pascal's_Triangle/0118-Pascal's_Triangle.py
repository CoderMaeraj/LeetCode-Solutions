class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        if numRows == 1:
            return [[1]]
        if numRows == 2:
            return [[1],[1,1]]
        res = [[1],[1,1]]
        
        last_row = res[-1]
        
        j = 2
        while(j < numRows):
            row = [1]
            for i in range(len(last_row)-1):
                row.append(last_row[i]+last_row[i+1])
            row.append(1)
            res.append(row)
            last_row = row
            j += 1
        return res