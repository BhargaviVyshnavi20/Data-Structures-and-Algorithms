
# Problem Link: https://leetcode.com/problems/count-and-say/
# Time Complexity: O(N * L)
# Space Complexity: O(L)
# N = Number of iterations, L = Maximum intermediate string length
#
# Approach:
# Start with the string "1" and generate the next sequence iteratively.
# Count consecutive identical characters and append their count followed
# by the character to construct the next sequence.

class Solution:
    def countAndSay(self, n: int) -> str:
        if n == 1:
            return "1"

        res = "1"
        for _ in range(n - 1):
            i = 0
            next_res = []

            while i < len(res):
                count = 1
                while i + 1 < len(res) and res[i] == res[i + 1]:
                    i += 1
                    count += 1

                next_res.append(str(count))
                next_res.append(res[i])
                i += 1

            res = ''.join(next_res)

        return res
