
class Solution:
    def findPaths(self, m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:

        MOD = 10**9 + 7

        dp = [[0] * n for _ in range(m)]
        dp[startRow][startColumn] = 1

        result = 0

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for move in range(maxMove):
            new_dp = [[0] * n for _ in range(m)]

            for i in range(m):
                for j in range(n):

                    if dp[i][j] > 0:

                        for dx, dy in directions:
                            x = i + dx
                            y = j + dy

                            if x < 0 or x >= m or y < 0 or y >= n:
                                result = (result + dp[i][j]) % MOD

                            else:
                                new_dp[x][y] = (
                                    new_dp[x][y] + dp[i][j]
                                ) % MOD

            dp = new_dp

        return result
