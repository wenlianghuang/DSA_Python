from typing import List

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stock = []
        next_greater = {}
        for num in nums2:
            while stock and stock[-1] < num:
                next_greater[stock.pop()] = num
            stock.append(num)
        return [next_greater.get(num, -1) for num in nums1]