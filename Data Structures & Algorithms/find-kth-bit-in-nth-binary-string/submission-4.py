class Solution:
    def findKthBit(self, n: int, k: int) -> str:
        flipped = 0

        while n > 1:
            m = 1 << (n - 1)
            if k == m:
                return str(1 ^ flipped)
            if k > m:
                k = 2 * m - k
                flipped ^= 1
            n -= 1
        return str(flipped)