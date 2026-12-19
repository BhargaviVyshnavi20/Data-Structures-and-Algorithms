"""
Problem Link:
https://takeuforward.org/practice/dsa/minimum-number-of-platforms-required-for-a-railway

Approaches:

1. Greedy with Sorting and Two Pointers (Optimal)
   Sort the arrival and departure times independently.
   - Initialize two pointers: one for arrivals and one for departures.
   - If the next train arrives before the earliest departing train,
     increment the number of platforms needed.
   - Otherwise, a train has departed, so decrement the platforms needed.
   - Update the maximum number of platforms required after each event.
   - The maximum value represents the minimum platforms needed
     to accommodate all trains.
   - Time: O(n log n)
   - Space: O(1) auxiliary space (in-place sorting)
"""

def findPlatform(self, Arrival, Departure):
    #your code goes here
    n = len(Arrival)
    Arrival.sort()
    Departure.sort()

    platforms_needed = 1
    maxPlatforms = 1

    i = 1
    j = 0

    while i < n and j < n:
        if Arrival[i] < Departure[j]:
            platforms_needed += 1
            i += 1
        else:
            platforms_needed -= 1
            j += 1

        maxPlatforms = max(platforms_needed, maxPlatforms)
    
    return maxPlatforms