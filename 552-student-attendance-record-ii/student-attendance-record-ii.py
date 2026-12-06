
class Solution:
    def checkRecord(self, n: int) -> int:
        MOD = 10**9 + 7

        dp = [[0] * 3 for _ in range(2)]
        dp[0][0] = 1

        for i in range(n):
            new_dp = [[0] * 3 for _ in range(2)]

            for a in range(2):
                for l in range(3):
                    ways = dp[a][l]

                    # Add Present (P)
                    new_dp[a][0] += ways

                    # Add Absent (A)
                    if a == 0:
                        new_dp[1][0] += ways

                    # Add Late (L)
                    if l < 2:
                        new_dp[a][l + 1] += ways

            dp = new_dp

            for a in range(2):
                for l in range(3):
                    dp[a][l] %= MOD

        return sum(sum(row) for row in dp) % MOD
