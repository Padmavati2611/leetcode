
import random

class Solution:

    def __init__(self, m: int, n: int):
        self.m = m
        self.n = n
        self.total = m * n
        self.remaining = self.total
        self.map = {}

    def flip(self) -> list[int]:
        r = random.randint(0, self.remaining - 1)

        x = self.map.get(r, r)

        self.remaining -= 1

        self.map[r] = self.map.get(self.remaining, self.remaining)

        return [x // self.n, x % self.n]

    def reset(self) -> None:
        self.remaining = self.total
        self.map = {}
