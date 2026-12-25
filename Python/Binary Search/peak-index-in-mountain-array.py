"""
Problem Link:
https://leetcode.com/problems/peak-index-in-a-mountain-array/

Approaches:

1. Brute Force
   - Traverse the array and compare each element with its neighbors.
   - If an element is greater than both its previous and next elements,
     return its index as the peak.
   - Time: O(n)
   - Space: O(1)

2. Binary Search (Optimal)
   - Calculate the middle index and compare arr[mid] with arr[mid + 1].
   - If arr[mid] < arr[mid + 1], the array is increasing at mid,
     so search the right half.
   - Otherwise, search the left half, including mid.
   - Continue until low and high converge.
   - Return the converged index as the peak.
   - Time: O(log n)
   - Space: O(1)
"""

def peakIndexInMountainArray(self, arr: List[int]) -> int:

    n = len(arr)

    # brute force 
    # if n == 1:
    #      return 0
    
    # if arr[0] > arr[1]:
    #     return 0
    
    # if arr[n-1] > arr[n-2]:
    #     return n - 1
    
    # for i in range(1, n-1):
    #     if arr[i] > arr[i - 1] and arr[i] > arr[i + 1]:
    #         return i
    
    low = 0
    high = n - 1

    while low < high :
        mid = low + (high - low) // 2

        if arr[mid] < arr[mid + 1]:
            low = mid + 1
        else:
            high = mid
    
    return low