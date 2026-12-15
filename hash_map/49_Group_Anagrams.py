class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hash_map = {}
        for str in strs:
            sorted_str = ''.join(sorted(str))
            if sorted_str not in hash_map:
                hash_map[sorted_str] = []
            hash_map[sorted_str].append(str)
        return list(hash_map.values())

if __name__ == "__main__":
    solution = Solution()
    print(solution.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))