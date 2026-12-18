"""
Problem Link:
https://takeuforward.org/practice/dsa/insert-interval

Approaches:

1. Greedy with Three Phases (Optimal)
   Process the sorted intervals in three phases.
   - First, append all intervals that end before the new interval starts.
   - Next, merge all overlapping intervals with the new interval by
     updating its starting time to the minimum start and ending time
     to the maximum end.
   - Append the merged interval to the result.
   - Finally, append all remaining intervals that start after the
     merged interval ends.
   - Time: O(n)
   - Space: O(n)
"""

def insertNewInterval(self, Intervals, newInterval):
        #your code goes here
        n = len(Intervals)
        res = []

        i = 0

        while i < n and Intervals[i][1] < newInterval[0]:
            res.append(Intervals[i])
            i += 1

        while i < n  and Intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(Intervals[i][0], newInterval[0])
            newInterval[1] = max(Intervals[i][1], newInterval[1])

            i += 1
        res.append(newInterval)

        while i < n:
            res.append(Intervals[i])
            i += 1
        
        return res