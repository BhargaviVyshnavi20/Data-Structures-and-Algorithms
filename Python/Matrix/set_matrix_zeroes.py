
"""
Problem Link:
https://leetcode.com/problems/set-matrix-zeroes/

Approaches:

1. Using Extra Row and Column Arrays
   Maintain two boolean arrays:
   - row[i] indicates whether row i contains a zero.
   - col[j] indicates whether column j contains a zero.

   First traverse the matrix and mark the corresponding
   rows and columns whenever a zero is encountered.

   Traverse the matrix again and set elements to zero
   if their row or column is marked.
   - Time: O(n * m)
   - Space: O(n + m)
"""

# =====================================================
# Approach 1: Using Extra Row and Column Arrays
# =====================================================

from git import List


class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:

        n = len(matrix)
        m = len(matrix[0])

        # Track rows and columns containing zeros
        row = [False] * n
        col = [False] * m

        # Mark rows and columns containing zeros
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    row[i] = True
                    col[j] = True

        # Set elements to zero based on marked rows and columns
        for i in range(n):
            for j in range(m):
                if row[i] or col[j]:
                    matrix[i][j] = 0
