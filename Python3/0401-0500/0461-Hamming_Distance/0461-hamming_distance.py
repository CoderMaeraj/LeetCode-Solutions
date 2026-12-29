class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        x_bin = bin(x)[2:]
        y_bin = bin(y)[2:]

        max_bits = max(len(x_bin),len(y_bin))

        x_bin = x_bin.zfill(max_bits)
        y_bin = y_bin.zfill(max_bits)

        ans = 0
        for i in range(max_bits):
            if x_bin[i] != y_bin[i]:
                ans += 1
        return ans