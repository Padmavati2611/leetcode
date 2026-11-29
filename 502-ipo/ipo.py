import heapq

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:

        projects = sorted(zip(capital, profits))

        max_heap = []
        i = 0

        for _ in range(k):

            # Add all projects we can afford
            while i < len(projects) and projects[i][0] <= w:
                heapq.heappush(max_heap, -projects[i][1])
                i += 1

            # If no project is affordable, stop
            if not max_heap:
                break

            # Choose the project with maximum profit
            w += -heapq.heappop(max_heap)

        return w