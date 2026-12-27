class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        m = len(matrix)
        n = len(matrix[0])
        r = len(matrix[0]) * len(matrix) - 1

        while l < r:
            mid = l + r >> 1
            if matrix[mid // n][mid % n] >= target:
                r = mid
            else:
                l = mid + 1

        return matrix[l // n][l % n] == target