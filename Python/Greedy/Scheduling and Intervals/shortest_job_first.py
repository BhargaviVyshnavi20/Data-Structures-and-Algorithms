"""
Problem Link:
https://takeuforward.org/practice/dsa/shortest-job-first

Approaches:

1. Greedy with Sorting (Optimal)
   Sort the burst times in ascending order so that shorter processes
   execute before longer processes.
   - Maintain the cumulative execution time of completed processes.
   - Add the cumulative time to the total waiting time for each process.
   - Divide the total waiting time by the number of processes to
     calculate the average waiting time.
   - This greedy strategy minimizes the average waiting time.
   - Time: O(n log n)
   - Space: O(1) auxiliary space (in-place sorting)
"""

def solve(self, bt):
    #your code goes here
    n = len(bt)
    bt.sort()

    waiting_time = 0
    time = 0

    for i in range(n - 1):
        time += bt[i]
        waiting_time += time
    
    return waiting_time // len(bt)