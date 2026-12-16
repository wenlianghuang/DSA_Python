from typing import List
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0
        print(num_set)
        for num in num_set:
            if num - 1 not in num_set:
                current_num = num
                current_streak = 1
                while current_num + 1 in num_set:
                    current_num += 1
                    current_streak += 1
                longest = max(longest, current_streak)
        return longest

if __name__ == "__main__":
    solution = Solution()
    nums = [0,3,7,2,5,8,4,6,0,1]
    print(solution.longestConsecutive(nums))
    nums = [100, 4, 200, 1, 3, 2]
    print(solution.longestConsecutive(nums))