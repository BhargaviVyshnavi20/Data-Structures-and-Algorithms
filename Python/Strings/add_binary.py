
# Problem Link: https://leetcode.com/problems/add-binary/
# Time Complexity: O(N + M)
# Space Complexity: O(N + M)
# N = Length of string a, M = Length of string b
#
# Approach:
# Traverse both binary strings from right to left and add corresponding bits.
# Calculate the resulting digit and carry, then reverse the result to obtain
# the final binary sum.

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        
        i = len(a) - 1
        j = len(b) - 1
        carry = 0
        res = ""

        while i > -1 or j > -1 or carry:
            a_int = int(a[i]) if i >= 0 else 0
            b_int = int(b[j]) if j >= 0 else 0

            total = a_int + b_int + carry
            digit = total % 2
            carry = total // 2

            res = res + str(digit)

            i -= 1
            j -= 1

        return res[::-1]
