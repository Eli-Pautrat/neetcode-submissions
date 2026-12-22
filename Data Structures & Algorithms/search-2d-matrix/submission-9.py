class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix[0]) - 1
        start = 0
        for i in matrix:
            if i[len(i) - 1] < target and len(matrix) > 1:
                start += 1
                continue
            elif i[len(i) - 1] > target or len(matrix) == 1:
                while l <= r:
                    m = (l + r) // 2
                    if matrix[start][m] > target:
                        r = m - 1
                    elif matrix[start][m] < target:
                        l = m + 1
                    elif matrix[start][m] == target:
                        return True
            elif i[len(i) - 1] == target:
                return True
        return False