from typing import List
import heapq

class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        if not nums1 or not nums2 or k == 0:
            return []
        heap = []
        for i in range(len(nums1)):
            heapq.heappush(heap, (nums1[i] + nums2[0], i, 0))
        ans = []
        while heap and len(ans) < k:
            _,i,j = heapq.heappop(heap)
            ans.append([nums1[i], nums2[j]])
            if j + 1 < len(nums2):
                heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
        return ans

if __name__ == "__main__":
    solution = Solution()
    print(solution.kSmallestPairs([1,7,11], [2,4,6], 3))
    print(solution.kSmallestPairs([1,1,2], [1,2,3], 2))
    print(solution.kSmallestPairs([1,2], [3], 3))
    print(solution.kSmallestPairs([1,2,3], [4,5,6], 4))
    print(solution.kSmallestPairs([1,2,3], [4,5,6], 4))