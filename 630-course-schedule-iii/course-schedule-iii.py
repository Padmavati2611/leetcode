
import heapq
from typing import List

class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        courses.sort(key=lambda x: x[1])

        max_heap = []
        total_time = 0

        for duration, last_day in courses:
            total_time += duration
            heapq.heappush(max_heap, -duration)

            if total_time > last_day:
                longest = -heapq.heappop(max_heap)
                total_time -= longest

        return len(max_heap)
