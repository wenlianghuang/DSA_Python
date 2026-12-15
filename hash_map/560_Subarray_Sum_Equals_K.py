class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        hash_map = {0: 1}
        sum = 0
        count = 0
        for num in nums:
            sum += num
            if sum - k in hash_map:
                count += hash_map[sum - k]
            hash_map[sum] = hash_map.get(sum, 0) + 1
        return count

if __name__ == "__main__":
    solution = Solution()
    print(solution.subarraySum([1,1,1], 2))
    print(solution.subarraySum([1,2,3,4,5], 3))
    print(solution.subarraySum([1,-1,1], 0))
    print(solution.subarraySum([1,2,3,4,5], 10)) 