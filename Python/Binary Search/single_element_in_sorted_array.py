"""
Problem Link:
https://leetcode.com/problems/single-element-in-a-sorted-array/

Approaches:

1. Brute Force (Using Loops)
   - Handle edge cases where the array contains only one element or
     the unique element is at either boundary.
   - Traverse the array and compare each element with its neighbors.
   - Return the element that differs from both neighbors.
   - Time: O(n)
   - Space: O(1)

2. Hash Map (Using Counter)
   - Use Counter to store the frequency of each element.
   - Traverse the frequency map and find the element that appears once.
   - Return the unique element.
   - Time: O(n)
   - Space: O(n)

3. Binary Search (Optimal)
   - Handle the single-element array as an edge case.
   - Calculate the middle index and adjust it to an even index.
   - If nums[mid] == nums[mid + 1], the unique element lies in the
     right half, so update low = mid + 2.
   - Otherwise, search the left half, including mid, by updating high = mid.
   - Continue until low and high converge.
   - Return nums[low].
   - Time: O(log n)
   - Space: O(1)
"""

def singleNonDuplicate(self, nums: List[int]) -> int:
    n = len(nums)
    # brute force - using loops
    # if n % 2 == 0: return -1

    # if n == 1: return nums[0]
    # if nums[0] != nums[1]: return nums[0]
    # if nums[n- 1] != nums[n - 2]: return nums[n-1]
    
    # for i in range(1, n-1):
    #     if nums[i] != nums[i-1] and nums[i] != nums[i+1]:
    #         return nums[i]
    # return -1  

    # hashamp approach 
    # map = Counter(nums)
    # for key, val in map.items():
    #     if val == 1:
    #         return key 

    # return -1


    # Binary Search Approach
    low = 0
    high = n - 1
    if n == 1: return nums[0]

    while low < high:
        mid = low + (high - low) // 2

        if mid % 2 != 0:
            mid = mid - 1
        
        if nums[mid] == nums[mid + 1]:
            low = mid + 2
        else:
            high = mid 
        
    return nums[low]
            

    