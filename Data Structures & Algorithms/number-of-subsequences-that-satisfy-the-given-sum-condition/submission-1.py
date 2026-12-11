class Solution:
    def numSubseq(self, nums: List[int], target: int) -> int:
        nums.sort()
        MOD = int(1e9 + 7)
        N = len(nums)
        res = 0

        for i in range(N):
            if nums[i] * 2 > target:
                break

            l, r = i, N -1
            while l <= r:
                m = (l + r) // 2
                if nums[m] + nums[i] <= target:
                    l = m + 1
                else:
                    r = m - 1
            
            count = pow(2, r - i, MOD)
            res = (res + count) % MOD
        
        return res