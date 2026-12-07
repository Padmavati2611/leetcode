
class Solution:
    def nearestPalindromic(self, n: str) -> str:
        length = len(n)
        num = int(n)

        prefix = int(n[:(length + 1) // 2])

        candidates = set()

        # Boundary palindrome candidates
        candidates.add(10 ** length + 1)
        candidates.add(10 ** (length - 1) - 1)

        # Generate palindromes from nearby prefixes
        for p in [prefix - 1, prefix, prefix + 1]:
            left = str(p)

            if length % 2 == 0:
                palindrome = left + left[::-1]
            else:
                palindrome = left + left[:-1][::-1]

            candidates.add(int(palindrome))

        # Remove the original number
        candidates.discard(num)

        # Find closest palindrome
        answer = min(candidates, key=lambda x: (abs(x - num), x))

        return str(answer)
