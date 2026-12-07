
from collections import defaultdict
from typing import List

class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        gaps = defaultdict(int)

        for row in wall:
            position = 0

            for brick in row[:-1]:
                position += brick
                gaps[position] += 1

        if not gaps:
            return len(wall)

        return len(wall) - max(gaps.values())
