class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0 
        right = len(numbers) - 1
        while left < right:
            if numbers[left] + numbers[right] == target:
                return [left + 1, right + 1]
            elif numbers[left] + numbers[right] < target:
                left += 1
            else:
                right -= 1
        return []

if __name__ == "__main__":
    solution = Solution()
    print(solution.twoSum([2,7,11,15], 9))
    print(solution.twoSum([2,3,4], 6))
    print(solution.twoSum([-1,0], -1))
    print(solution.twoSum([5,25,75], 100))