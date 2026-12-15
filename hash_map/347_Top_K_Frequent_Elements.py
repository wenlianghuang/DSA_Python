class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hash_map = {}
        for num in nums:
            hash_map[num] = hash_map.get(num,0) + 1
        print(hash_map)
        sorted_hash_map = sorted(hash_map.items(), key=lambda x: x[1], reverse=True) # sort the hash map by value in descending order
        print(sorted_hash_map)
        return [item[0] for item in sorted_hash_map[:k]]

if __name__ == "__main__":
    solution = Solution()
    print(solution.topKFrequent([1,1,1,2,2,3], 2))
    print(solution.topKFrequent([1], 1))