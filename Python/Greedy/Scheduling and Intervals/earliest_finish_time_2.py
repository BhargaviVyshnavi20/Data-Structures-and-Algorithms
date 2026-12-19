"""
Problem Link:
https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-ii/description/

Time Complexity: O(n + m)
Space Complexity: O(1)

Approach:
- Find the minimum finishing time among all land rides and water rides.
- Calculate the earliest completion time for both possible ride orders:
  land followed by water, and water followed by land.
- Return the minimum completion time from the two possibilities.
"""

from typing import List


class Solution:
    def earliestFinishTime(
        self,
        landStartTime: List[int],
        landDuration: List[int],
        waterStartTime: List[int],
        waterDuration: List[int]
    ) -> int:

        n, m = len(landStartTime), len(waterStartTime)

        min_land_time = float('inf')
        min_water_time = float('inf')

        land_water = float('inf')
        water_land = float('inf')

        # Find minimum finishing time for land rides
        for i in range(n):
            min_land_time = min(
                min_land_time,
                landStartTime[i] + landDuration[i]
            )

        # Find minimum finishing time for water rides
        for i in range(m):
            min_water_time = min(
                min_water_time,
                waterStartTime[i] + waterDuration[i]
            )

        # Land ride followed by water ride
        for i in range(m):
            land_water = min(
                land_water,
                max(min_land_time, waterStartTime[i]) + waterDuration[i]
            )

        # Water ride followed by land ride
        for i in range(n):
            water_land = min(
                water_land,
                max(min_water_time, landStartTime[i]) + landDuration[i]
            )

        return min(land_water, water_land)