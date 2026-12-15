from typing import List
import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        while left < right:
            mid = (left + right) // 2
            if self.canEat(piles, mid, h):
                right = mid
            else:
                left = mid + 1
        return left

    def canEat(self, piles: List[int], speed: int, h: int) -> bool:
        time = 0
        for pile in piles:
            time += math.ceil(pile / speed)
        return time <= h

if __name__ == "__main__":
    piles = [3, 6, 7, 11]
    h = 8
    solution = Solution()
    print(solution.minEatingSpeed(piles, h))