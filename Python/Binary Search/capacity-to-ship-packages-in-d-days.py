"""
Problem Link:
https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

Approaches:

1. Linear Search (Brute Force)
   - Set the minimum possible capacity to the maximum package weight
     and the maximum capacity to the sum of all package weights.
   - Iterate through every possible capacity in this range.
   - For each capacity, calculate the number of days required to ship
     all packages while preserving their original order.
   - If the required days are less than or equal to the given days,
     return the current capacity.
   - Time: O(n * (sum(weights) - max(weights) + 1))
   - Space: O(1)

2. Binary Search on Answer (Optimal)
   - Search for the minimum feasible capacity in the range
     [max(weights), sum(weights)].
   - Use the countDays helper function to calculate the number of
     days required for a given capacity.
   - If the required days are within the given limit, search for
     a smaller capacity.
   - Otherwise, increase the capacity by searching the right half.
   - Continue until low and high converge.
   - Return the minimum feasible capacity.
   - Time: O(n log(sum(weights) - max(weights) + 1))
   - Space: O(1)
"""

def shipWithinDays(self, weights: List[int], days: int) -> int:
    n = len(weights)
    # minimun = max weight in weights array
    minimum = max(weights)
    # maximum = sum of all the weights in input array
    maximum = sum(weights)
        
    # for capacity in range(minimum, maximum + 1):
    #     d = 1
    #     curr_weight = 0

    #     for j in range(n):
    #         if curr_weight + weights[j] <= capacity:
    #             curr_weight += weights[j]
    #         else:
    #             d +=1
    #             curr_weight = weights[j]
    #     if d <= days:
    #         return capacity
    
    # return -1

    # Binary Search

    def countDays(weights, capacity):
        d = 1
        curr_weight = 0

        for j in range(n):
            if curr_weight + weights[j] <= capacity:
                curr_weight += weights[j]
            else:
                d +=1
                curr_weight = weights[j]
        
        return d
    
    low = minimum
    high = maximum

    while low < high:

        mid = low + (high - low) // 2

        needed_days = countDays(weights, mid)

        if needed_days <= days:
            high = mid
        else:
            low = mid + 1
    
    return low