from typing import List

class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        max_sum = float('-inf')
        current_sum = 0
        for i in range(len(nums)):
            current_sum += nums[i]
            if i >= k - 1:
                max_sum = max(max_sum, current_sum)
                current_sum -= nums[i - k + 1]
        return max_sum / k

if __name__ == "__main__":
    solution = Solution()
    print(solution.findMaxAverage([1,12,-5,-6,50,3], 4))
    print(solution.findMaxAverage([5], 1))
    print(solution.findMaxAverage([-1], 1))
    print(solution.findMaxAverage([0,1,1,3,3], 4))
    print(solution.findMaxAverage([4,0,4,3,3], 5))
    print(solution.findMaxAverage([1,12,-5,-6,50,3], 4))
    print(solution.findMaxAverage([5], 1))
    print(solution.findMaxAverage([-1], 1))
    print(solution.findMaxAverage([0,1,1,3,3], 4))
    print(solution.findMaxAverage([4,0,4,3,3], 5))