"""
Problem Link:
https://leetcode.com/problems/find-peak-element/

Approaches:

1. Brute Force
   - Check whether the first or last element is a peak.
   - Traverse the remaining elements and check whether an element
     is greater than both its neighbors.
   - Return the index of the first peak found.
   - Time: O(n)
   - Space: O(1)

2. Binary Search (Optimal)
   - Calculate the middle index and compare nums[mid] with nums[mid + 1].
   - If nums[mid] < nums[mid + 1], search the right half.
   - Otherwise, search the left half, including mid.
   - Continue until low and high converge.
   - Return the converged index as the peak element.
   - Time: O(log n)
   - Space: O(1)
"""

def findPeakElement(self, nums: List[int]) -> int:

        n = len(nums)

        # brute force 
        # if n == 1:
        #      return 0
        
        # if nums[0] > nums[1]:
        #     return 0
        
        # if nums[n-1] > nums[n-2]:
        #     return n - 1
        
        # for i in range(1, n-1):
        #     if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
        #         return i

        low = 0
        high = n - 1

        while low < high :
            mid = low + (high - low) // 2

            if nums[mid] < nums[mid + 1]:
                low = mid + 1
            else:
                high = mid
        
        return low
        