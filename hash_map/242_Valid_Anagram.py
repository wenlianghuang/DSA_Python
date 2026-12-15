class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        hash_map = {}
        for char in s:
            hash_map[char] = hash_map.get(char,0) + 1
        for char in t:
            hash_map[char] = hash_map.get(char,0) - 1
        for value in hash_map.values():
            if value != 0:
                return False
        return True

if __name__ == "__main__":
    solution = Solution()
    print(solution.isAnagram("anagram", "nagaram"))
    print(solution.isAnagram("rat", "car"))