from collections import defaultdict
from functools import lru_cache


class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        n = len(ring)
        positions = defaultdict(list)
        for idx, ch in enumerate(ring):
            positions[ch].append(idx)

        @lru_cache(None)
        def dp(key_idx: int, ring_pos: int) -> int:
            if key_idx == len(key):
                return 0

            target = key[key_idx]
            best = float("inf")

            for next_pos in positions[target]:
                cw = (next_pos - ring_pos) % n
                ccw = (ring_pos - next_pos) % n
                steps = min(cw, ccw) + 1 + dp(key_idx + 1, next_pos)
                if steps < best:
                    best = steps

            return best

        return dp(0, 0)