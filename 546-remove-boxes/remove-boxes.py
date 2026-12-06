
from functools import lru_cache

class Solution:
    def removeBoxes(self, boxes: list[int]) -> int:

        @lru_cache(None)
        def dp(left, right, k):

            if left > right:
                return 0

            # Combine consecutive boxes of the same colour
            while left < right and boxes[left] == boxes[left + 1]:
                left += 1
                k += 1

            # Option 1: Remove the current group immediately
            result = (k + 1) ** 2 + dp(left + 1, right, 0)

            # Option 2: Merge with a matching box later
            for i in range(left + 1, right + 1):

                if boxes[i] == boxes[left]:

                    result = max(
                        result,
                        dp(left + 1, i - 1, 0)
                        + dp(i, right, k + 1)
                    )

            return result

        return dp(0, len(boxes) - 1, 0)
