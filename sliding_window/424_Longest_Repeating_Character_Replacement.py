from typing import List

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = [0] * 26
        left = 0
        max_freq = 0
        ans = 0
        for right,ch in enumerate(s):
            idx = ord(ch) - ord('A')
            count[idx] += 1
            max_freq = max(max_freq, count[idx])
            while right - left + 1 - max_freq > k:
                count[ord(s[left]) - ord('A')] -= 1
                left += 1
            ans = max(ans, right - left + 1)
        return ans

if __name__ == "__main__":
    solution = Solution()
    print(solution.characterReplacement("AABABBA", 1))
