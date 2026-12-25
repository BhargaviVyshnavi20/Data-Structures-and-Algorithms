"""
Problem Link:
https://leetcode.com/problems/koko-eating-bananas/

Approaches:

1. Linear Search (Brute Force)
   - Find the maximum pile size to determine the upper limit of the
     possible eating speeds.
   - Iterate through every possible speed from 1 to max(piles).
   - For each speed, calculate the total hours required to finish
     all piles using ceiling division.
   - Return the first speed for which the total hours are less than
     or equal to h.
   - Time: O(n * m), where m = max(piles)
   - Space: O(1)

2. Binary Search on Answer (Optimal)
   - Search for the minimum possible eating speed in the range
     [1, max(piles)].
   - Calculate the middle speed and determine the total hours
     required to finish all piles.
   - If the required hours are less than or equal to h, the speed
     is feasible, so search for a smaller speed.
   - Otherwise, increase the minimum speed by searching the right half.
   - Continue until low and high converge.
   - Return the minimum feasible eating speed.
   - Time: O(n log m), where m = max(piles)
   - Space: O(1)
"""

def minEatingSpeed(self, piles: List[int], h: int) -> int:

    # linear approach or brute force
    n = len(piles)
    # max_ele = max(piles)

    # for i in range(1, max_ele+1): # speed 1 to max_ele, for every speed check the entire array 
    #     hours = 0 
    #     for j in range(n): # T.C : O(m. n) where m is the value from 1 to max_ele
    #         hours += math.ceil(piles[j] / i)
        
    #     if hours <= h:
    #         return i
    
    # return max_ele


    # Binary Search
    low = 1 
    high = max(piles)
    

    while low < high:
        
        mid = low + (high - low) // 2
        hours = 0
        for i in range(n):
            hours += math.ceil(piles[i] / mid)

        if hours <= h:
            high = mid
        else:
            low = mid + 1
    
    return low # return high

    



    