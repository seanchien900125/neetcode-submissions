class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        r, c = len(matrix), len(matrix[0])
        l_i, r_i = 0, r * c - 1

        while l_i <= r_i:

            m = (l_i + r_i) // 2
            m_r = m // c
            m_c = m % c

            if matrix[m_r][m_c] < target:
                l_i = m + 1
            elif matrix[m_r][m_c] > target:
                r_i = m - 1
            else:
                return True

        return False