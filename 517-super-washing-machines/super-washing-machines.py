
class Solution:
    def findMinMoves(self, machines: list[int]) -> int:
        total = sum(machines)
        n = len(machines)

        if total % n != 0:
            return -1

        target = total // n
        moves = 0
        balance = 0

        for load in machines:
            diff = load - target
            balance += diff

            moves = max(moves, diff, abs(balance))

        return moves
