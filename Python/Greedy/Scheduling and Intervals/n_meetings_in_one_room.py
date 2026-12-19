"""
Problem Link:
https://takeuforward.org/practice/dsa/n-meetings-in-one-room

Approaches:

1. Greedy with Sorting (Optimal)
   Store the start and end times of meetings as pairs and sort them
   based on their ending times.
   - Select the meeting that finishes earliest.
   - Maintain the ending time of the last selected meeting.
   - Select the next meeting only if its starting time is strictly
     greater than the previous meeting's ending time.
   - This greedy strategy maximizes the number of non-overlapping meetings.
   - Time: O(n log n)
   - Space: O(n)
"""

def maxMeetings(self, start, end):
        #your code goes here
        n = len(start)

        slots = list(zip(start, end))
        slots.sort(key=lambda x : x[1])
        
        count = 1

        i = 1
        j = 0

        free = slots[0][1]

        while i < n and j < n:

            if slots[i][0] > free:
                count += 1
                free = slots[i][1]

                i += 1
                j += 1
            else:
                i += 1

            
        
        return count