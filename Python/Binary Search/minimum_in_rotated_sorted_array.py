"""
Problem Link:
https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

Approaches:

1. Modified Binary Search (Optimal)
   Use binary search to identify the unsorted portion of the rotated array.
   - Calculate the middle index.
   - If nums[low] <= nums[mid] <= nums[high], the current search
     range is sorted, so nums[low] is the minimum.
   - If nums[low] > nums[mid], the left portion is unsorted,
     so search the left half, including mid.
   - Otherwise, search the right half by updating low = mid + 1.
   - Continue until low and high converge.
   - Return nums[low] as the minimum element.
   - Time: O(log n)
   - Space: O(1)
"""

def findMin(self, nums: List[int]) -> int:
    n = len(nums)

    low = 0
    high = n - 1

    while low < high :
        
        mid = low + (high - low) // 2

        # array with zero rotations
        if nums[low] <= nums[mid] <= nums[high]:
            return nums[low]

        # find unsorted region because element is in unsorted region 
        if nums[low] > nums[mid]:  # left part is unsorted
            high = mid

        else:
            low = mid + 1
    
    return nums[low]