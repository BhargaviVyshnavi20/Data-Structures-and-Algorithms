# Problem: Trapping Rain Water
# Problem Link: https://www.geeksforgeeks.org/problems/trapping-rain-water-1587115621/1
# Approach: Use two pointers and maintain the maximum heights
# from the left and right sides to calculate trapped water.
# Time Complexity: O(n)
# Space Complexity: O(1)


class TrappingRainWater:

    def maxWater(self, arr: list[int]) -> int:
        n = len(arr)

        if n == 0:
            return 0

        left = 0
        right = n - 1

        leftmax = arr[left]
        rightmax = arr[right]

        water = 0

        while left < right:

            if leftmax < rightmax:
                left += 1

                leftmax = max(leftmax, arr[left])

                water += leftmax - arr[left]

            else:
                right -= 1

                rightmax = max(rightmax, arr[right])

                water += rightmax - arr[right]

        return water


if __name__ == "__main__":
    arr = [3, 0, 1, 0, 4, 0, 2]

    solution = TrappingRainWater()
    result = solution.maxWater(arr)

    print("Trapped Rain Water:", result)