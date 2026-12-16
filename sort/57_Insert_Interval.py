from typing import List

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort(key=lambda x: x[0])
        merged = []
        for interval in intervals:
            if not merged or merged[-1][1] < interval[0]:
                merged.append(interval)
            else:
                merged[-1][1] = max(merged[-1][1], interval[1])
        return merged

if __name__ == "__main__":
    solution = Solution()
    print(solution.insert([[1,3],[6,9]], [2,5]))
    print(solution.insert([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8]))
    print(solution.insert([], [5,7]))
    print(solution.insert([[1,5]], [2,3]))
    print(solution.insert([[1,5]], [6,8]))
    print(solution.insert([[1,5]], [0,0]))
    print(solution.insert([[1,5]], [0,6]))
    print(solution.insert([[1,5]], [0,6]))