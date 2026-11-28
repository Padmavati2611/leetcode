
class Solution:
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:
        result = []
        path = []

        def backtrack(start):
            if len(path) >= 2:
                result.append(path[:])

            used = set()

            for i in range(start, len(nums)):
                if nums[i] in used:
                    continue

                if not path or nums[i] >= path[-1]:
                    used.add(nums[i])
                    path.append(nums[i])

                    backtrack(i + 1)

                    path.pop()

        backtrack(0)
        return result
