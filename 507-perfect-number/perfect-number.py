import math


class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <= 1:
            return False

        total = 1
        limit = math.isqrt(num)
        for d in range(2, limit + 1):
            if num % d == 0:
                total += d
                pair = num // d
                if pair != d:
                    total += pair

        return total == num