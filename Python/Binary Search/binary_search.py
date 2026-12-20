"""
Problem Link:
https://leetcode.com/problems/binary-search/

Approaches:

1. Iterative Binary Search (Optimal)
   Apply binary search on the sorted array.
   - Initialize two pointers, low and high, representing the search range.
   - Calculate the middle index in each iteration.
   - If the middle element equals the target, return its index.
   - If the target is smaller, eliminate the right half.
   - Otherwise, eliminate the left half.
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
        elif target < nums[mid]:
            high = mid - 1
        else:
            low = mid + 1
    
    return -1
    