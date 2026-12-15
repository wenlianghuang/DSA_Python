from typing import List
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left = self.binarySearch(nums, target, True)
        right = self.binarySearch(nums, target, False)
        return [left, right]
    
    def binarySearch(self, nums: List[int], target: int, find_left: bool) -> int:
        left, right = 0, len(nums) - 1
        result = -1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                result = mid
                if find_left:
                    right = mid - 1
                else:
                    left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return result

if __name__ == "__main__":
    nums = [5, 7, 7, 8, 8, 10]
    target = 10
    solution = Solution()
    print(solution.searchRange(nums, target))