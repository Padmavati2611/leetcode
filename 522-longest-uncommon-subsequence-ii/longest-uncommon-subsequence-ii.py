
class Solution:
    def findLUSlength(self, strs: list[str]) -> int:

        def isSubsequence(a, b):
            i = 0

            for ch in b:
                if i < len(a) and a[i] == ch:
                    i += 1

            return i == len(a)

        strs.sort(key=len, reverse=True)

        for i, word in enumerate(strs):
            count = 0

            for j, other in enumerate(strs):
                if i != j and isSubsequence(word, other):
                    count += 1
                    break

            if count == 0:
                return len(word)

        return -1
