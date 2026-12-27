class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def timeSpent(piles, speed):
            res = 0
            for p in piles:
                res += math.ceil(p / speed)
            return res

        l = 1
        r = sum(piles)
        while l < r:
            mid = l + r >> 1
            if timeSpent(piles, mid) <= h:
                r = mid
            else:
                l = mid + 1
        return l 