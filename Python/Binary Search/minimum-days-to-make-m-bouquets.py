"""
Problem Link:
https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/

Approaches:

1. Linear Search (Brute Force)
   - Find the minimum and maximum bloom days.
   - Iterate through every possible day in this range.
   - For each day, use countBouquets() to count the number of
     bouquets that can be formed using adjacent bloomed flowers.
   - Reset the flower count whenever an unbloomed flower is encountered.
   - Return the first day on which at least m bouquets can be formed.
   - Return -1 if it is impossible to make the required bouquets.
   - Time: O(n * (maxDay - minDay + 1))
   - Space: O(1)

2. Binary Search on Answer (Optimal)
   - First check whether m * k exceeds the total number of flowers.
     If so, return -1.
   - Search for the minimum feasible day in the range
     [min(bloomDay), max(bloomDay)].
   - Use countBouquets() to calculate how many bouquets can be
     formed on the middle day.
   - If at least m bouquets can be formed, search for an earlier day.
   - Otherwise, search the right half for a later day.
   - Continue until low and high converge.
   - Return the minimum feasible day.
   - Time: O(n log(maxDay - minDay + 1))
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