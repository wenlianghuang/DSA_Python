from typing import List

class Solution:
    def isPalindrome(self, s: str) -> bool:
        left,right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True

if __name__ == "__main__":
    solution = Solution()
    print(solution.isPalindrome("A man, a plan, a canal: Panama"))
    print(solution.isPalindrome("race a car"))
    print(solution.isPalindrome(" "))
    print(solution.isPalindrome("0P"))
    print(solution.isPalindrome("ab2a"))
    print(solution.isPalindrome("ab2a"))