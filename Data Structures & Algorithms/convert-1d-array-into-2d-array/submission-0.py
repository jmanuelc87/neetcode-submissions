class Solution:
    def construct2DArray(self, original: List[int], m: int, n: int) -> List[List[int]]:
        res = [[0] * n for _ in range(m)]

        if len(original) < m * n:
            return []
        
        for i in range(m):
            for j in range(n):
                res[i][j] = original[i * n + j]

        return res
