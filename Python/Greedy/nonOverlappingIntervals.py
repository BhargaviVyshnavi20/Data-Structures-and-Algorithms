"""
Problem Link:
https://takeuforward.org/plus/dsa/problems/maximum-non-overlapping-intervals

Approaches:

1. Greedy with Sorting (Optimal)
   Sort the intervals based on their ending times.
   - Select the interval that finishes earliest as the first interval.
   - Maintain the ending time of the last selected interval.
   - If the next interval overlaps with the selected interval,
     increment the removal count.
   - Otherwise, update the ending time to the current interval's end.
   - This greedy strategy minimizes the number of intervals to remove.
   - Time: O(n log n)
   - Space: O(1) auxiliary space (in-place sorting)
"""

def MaximumNonOverlappingIntervals(self, Intervals):
        #your code goes here
        Intervals.sort(key=lambda x : x[1])
        count = 0
        prev = Intervals[0][1]

        for i in range(1, n):
            if prev > Intervals[i][0]:
                count += 1
            else:
                
                prev = Intervals[i][1]

        
        return count