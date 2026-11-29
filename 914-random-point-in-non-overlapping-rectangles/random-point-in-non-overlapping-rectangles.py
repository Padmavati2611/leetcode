import random
import bisect

class Solution:

    def __init__(self, rects: list[list[int]]):
        self.rects = rects
        self.prefix = []
        total = 0

        for x1, y1, x2, y2 in rects:
            points = (x2 - x1 + 1) * (y2 - y1 + 1)
            total += points
            self.prefix.append(total)

        self.total = total

    def pick(self) -> list[int]:
        k = random.randint(1, self.total)

        idx = bisect.bisect_left(self.prefix, k)

        if idx == 0:
            offset = k - 1
        else:
            offset = k - self.prefix[idx - 1] - 1

        x1, y1, x2, y2 = self.rects[idx]

        width = x2 - x1 + 1

        x = x1 + (offset % width)
        y = y1 + (offset // width)

        return [x, y]