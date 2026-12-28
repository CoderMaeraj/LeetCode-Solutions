class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        numRows = rowIndex + 1
        if numRows == 1:
            return [1]
        if numRows == 2:
            return [1,1]

        last_row = [1,1]
        
        j = 2
        while(j < numRows):
            row = [1]
            for i in range(len(last_row)-1):
                row.append(last_row[i]+last_row[i+1])
            row.append(1)
            last_row = row
            j += 1
        return last_row