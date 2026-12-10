class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        arrival_times = []

        for d, s in zip(dist, speed):
            arrival_times.append(math.ceil(d / s))

        res = 0
        for ith in range(len(arrival_times)):
            if ith < arrival_times[ith]:
                res += 1

        return res