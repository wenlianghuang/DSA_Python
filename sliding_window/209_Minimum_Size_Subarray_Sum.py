class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        right = 0
        min_length = float('inf')
        while right < len(nums):
            if sum(nums[left:right+1]) < target:
                right += 1
            else:
                min_length = min(min_length, right - left + 1)
                left += 1
        return min_length

if __name__ == "__main__":
    solution = Solution()
    print(solution.minSubArrayLen(7, [2,3,1,2,4,3]))
    print(solution.minSubArrayLen(4, [1,4,4]))
    print(solution.minSubArrayLen(11, [1,1,1,1,1,1,1,1]))