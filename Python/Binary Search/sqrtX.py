"""
Problem Link:
https://leetcode.com/problems/sqrtx/

Approaches:

1. Binary Search (Optimal)
   Apply binary search over the range [1, x] to find the integer square root.
   - Calculate the middle element and compare its square with x.
   - If mid * mid equals x, return mid.
   - If mid * mid is greater than x, search the left half.
   - Otherwise, update the answer to mid and search the right half.
   - Return the largest integer whose square is less than or equal to x.
   - Time: O(log x)
   - Space: O(1)
"""

def mySqrt(self, x: int) -> int:

        low = 1
        high = x
        ans = 1

        if x <= 1:
            return x

        while low <= high:
            mid = low + (high - low ) // 2

            if mid * mid == x:
                return mid
            
            if mid * mid > x :
                high = mid - 1
            else:
                ans = mid
                low = mid + 1
        
        return ans