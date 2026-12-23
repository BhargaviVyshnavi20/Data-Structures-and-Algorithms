"""
Problem Link:
https://leetcode.com/problems/search-in-rotated-sorted-array/

Approaches:

1. Modified Binary Search (Optimal)
   Apply binary search on the rotated sorted array.
   - Calculate the middle index and check if the target is found.
   - Determine which half of the array is sorted.
   - If the left half is sorted, check whether the target lies within its range.
   - Otherwise, check whether the target lies within the sorted right half.
   - Eliminate the half that cannot contain the target.
   - Continue until the target is found or the search range becomes empty.
   - Return -1 if the target is not present.
   - Time: O(log n)
   - Space: O(1)
"""

def search(self, nums: List[int], target: int) -> int:
    n = len(nums)
    low = 0
    high = n - 1

    while low <= high:
        
        mid = low + (high - low) // 2

        if nums[mid] == target:
            return mid

        ## check if the left half is sorted and the target lies in it 
        if nums[low] <= nums[mid]:
            if nums[low] <= target and nums[mid] > target:
                high = mid - 1
            else :
                low = mid + 1
        
        # right half is sorted
        else:
            if target > nums[mid] and target <= nums[high]:
                low = mid + 1
            else:
                high = mid - 1
    return -1