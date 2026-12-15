class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        hash_map = {}
        for num in nums:
            hash_map[num] = hash_map.get(num,0) + 1
        for key, value in hash_map.items():
            if value > len(nums)/2:
                return key
        return -1

if __name__ == "__main__":
    solution = Solution()
    print(solution.majorityElement([3,2,3]))
    print(solution.majorityElement([2,2,1,1,1,2,2]))