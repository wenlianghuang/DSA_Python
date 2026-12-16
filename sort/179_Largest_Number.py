from typing import List

class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        nums = [str(num) for num in nums]

        def cmp(a:str, b:str) -> int:
            if a + b > b + a:
                return -1
            if a + b < b + a:
                return 1
            return 0
        nums.sort(key=cmp_to_key(cmp))
        return "0" if nums[0] == "0" else "".join(nums)

if __name__ == "__main__":
    solution = Solution()
    print(solution.largestNumber([10,2]))
    print(solution.largestNumber([3,30,34,5,9]))
    print(solution.largestNumber([1]))
    print(solution.largestNumber([10]))
    print(solution.largestNumber([0,0]))
    print(solution.largestNumber([0,0,0]))
    print(solution.largestNumber([0,0,0,0]))
    print(solution.largestNumber([0,0,0,0,0]))