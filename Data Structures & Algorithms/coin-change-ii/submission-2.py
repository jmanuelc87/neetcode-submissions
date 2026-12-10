class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()

        def dfs(ith, reduce):
            if reduce == 0:
                return 1
            if ith >= len(coins):
                return 0
            
            res = 0
            if reduce >= coins[ith]:
                res = dfs(ith + 1, reduce)
                res += dfs(ith, reduce - coins[ith])
            return res

        return dfs(0, amount)
