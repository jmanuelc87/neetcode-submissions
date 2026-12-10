class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        arrival_times = []

        for d, s in zip(dist, speed):
            arrival_times.append(math.ceil(d / s))

        arrival_times.sort()

        res = 0
        for ith in range(len(arrival_times)):
            if ith >= arrival_times[ith]:
                return res
            res += 1

        return res