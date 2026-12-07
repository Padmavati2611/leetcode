
class Solution:
    def nextGreaterElement(self, n: int) -> int:
        digits = list(str(n))

        i = len(digits) - 2

        # Find the first digit smaller than the digit after it
        while i >= 0 and digits[i] >= digits[i + 1]:
            i -= 1

        # No greater arrangement exists
        if i == -1:
            return -1

        # Find the smallest digit greater than digits[i]
        j = len(digits) - 1

        while digits[j] <= digits[i]:
            j -= 1

        # Swap the two digits
        digits[i], digits[j] = digits[j], digits[i]

        # Reverse the remaining digits
        digits[i + 1:] = reversed(digits[i + 1:])

        result = int("".join(digits))

        # Check 32-bit signed integer limit
        if result > 2**31 - 1:
            return -1

        return result
