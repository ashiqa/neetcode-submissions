import math
class Solution:
    def hours_to_eat_banana(self, piles, cnt):
        sum = 0
        for bunch in piles:
            sum += math.ceil(bunch / cnt)
        return sum

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # k = 1 or max
        # k 1. 2 3 4 5 
        #   h1 h2 h3 h4 h5 
        #   F F F T T T
        # h_i < 9

        lo, hi = 1, max(piles)

        while lo < hi:
            mid = lo + (hi - lo) // 2
            if self.hours_to_eat_banana(piles, mid) <= h:
                hi = mid 
            else:
                lo = mid + 1
        return lo