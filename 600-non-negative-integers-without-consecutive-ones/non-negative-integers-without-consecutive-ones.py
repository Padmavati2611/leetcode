
class Solution:
    def findIntegers(self, n: int) -> int:
        bits = bin(n)[2:]
        length = len(bits)

        dp = [0] * (length + 1)

        dp[0] = 1
        dp[1] = 2

        for i in range(2, length + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        result = 0
        previous = 0

        for i in range(length):
            if bits[i] == '1':
                result += dp[length - i - 1]

                if previous == 1:
                    return result

                previous = 1
            else:
                previous = 0

        return result + 1
