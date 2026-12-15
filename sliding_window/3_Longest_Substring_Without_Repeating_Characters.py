class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hash_map = {}
        left = 0
        right = 0
        max_length = 0
        while right < len(s):
            if s[right] not in hash_map:
                hash_map[s[right]] = right
                right += 1
                max_length = max(max_length, right - left)
            else:
                left = hash_map[s[right]] + 1
                hash_map.pop(s[right])
        return max_length

if __name__ == "__main__":
    solution = Solution()
    print(solution.lengthOfLongestSubstring("abcabcbb"))
    print(solution.lengthOfLongestSubstring("bbbbb"))
    print(solution.lengthOfLongestSubstring("pwwkew"))