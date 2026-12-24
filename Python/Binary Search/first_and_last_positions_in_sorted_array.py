"""
Problem Link:
https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Approaches:

1. Binary Search (Two Passes) - Optimal
   Perform two separate binary searches on the sorted array.
   - First search: Find the first occurrence of the target by continuing
     the search in the left half whenever the target is found.
   - Second search: Find the last occurrence by continuing the search
     in the right half whenever the target is found.
   - Return both indices. If the target is absent, return [-1, -1].
   - Time: O(log n)
   - Space: O(1) auxiliary space
"""

def searchRange(self, nums: List[int], target: int) -> List[int]:

    def firstOccurence(arr, target):
        res = -1
        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = low +(high - low) // 2

            if arr[mid] == target:
                res = mid
                high = mid - 1
            elif target < arr[mid]:
                high = mid - 1
            else:
                low = mid + 1
        return res

    def lastOccurence(arr, target):
        res = -1
        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = low +(high - low) // 2

            if arr[mid] == target:
                res = mid
                low = mid + 1
            elif target < arr[mid]:
                high = mid - 1
            else:
                low = mid + 1
        return res

    
    return [firstOccurence(nums, target), lastOccurence(nums, target)]
    