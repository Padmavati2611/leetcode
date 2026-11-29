class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:

        rows = len(mat)
        cols = len(mat[0])

        result = []

        for d in range(rows + cols - 1):
            diagonal = []

            for r in range(rows):
                c = d - r

                if 0 <= c < cols:
                    diagonal.append(mat[r][c])

            if d % 2 == 0:
                diagonal.reverse()

            result.extend(diagonal)

        return result