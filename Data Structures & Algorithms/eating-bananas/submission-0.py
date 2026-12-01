class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def counthrs(rate):
            return sum([ -(-i//rate) for i in piles])
            
        n = len(piles)
        low = 1
        high = 10**9
        ans = -1

        while low <= high:

            mid = (low + high) // 2

            if counthrs(mid) <= h:
                ans = mid
                high = mid -1
            else:
                low = mid + 1
        

        return ans