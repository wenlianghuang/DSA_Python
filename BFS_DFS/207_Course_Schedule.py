from typing import List
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if not prerequisites:
            return True
        graph = [[] for _ in range(numCourses)]
        for course, pre in prerequisites:
            graph[course].append(pre)
        visited = [0 for _ in range(numCourses)]
        for course in range(numCourses):
            if not self.dfs(course, graph, visited):
                return False
        return True
        
    def dfs(self, course: int, graph: List[List[int]], visited: List[int]) -> bool:
        if visited[course] == 1:
            return False
        if visited[course] == 2:
            return True
        visited[course] = 1
        for pre in graph[course]:
            if not self.dfs(pre, graph, visited):
                return False
        visited[course] = 2
        return True

if __name__ == "__main__":
    numCourses = 2
    prerequisites = [[1, 0]]
    solution = Solution()
    print(solution.canFinish(numCourses, prerequisites))
    numCourses = 2
    prerequisites = [[1, 0], [0, 1]]
    solution = Solution()
    print(solution.canFinish(numCourses, prerequisites))
    numCourses = 3
    prerequisites = [[1, 0], [2, 1]]
    solution = Solution()
    print(solution.canFinish(numCourses, prerequisites))
    numCourses = 3
    prerequisites = [[1, 0], [2, 1], [0, 2]]
    solution = Solution()
    print(solution.canFinish(numCourses, prerequisites))