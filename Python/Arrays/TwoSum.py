# Problem: Two Sum
# Problem Link: https://leetcode.com/problems/two-sum/
# Approach: Use a hash map to store previously visited numbers and their indices.
# Time Complexity: O(n)
# Space Complexity: O(n)

class TwoSum:
    def two_sum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in seen:
                return [seen[complement], i]

            seen[nums[i]] = i

        return []


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9

    solution = TwoSum()
    result = solution.two_sum(nums, target)

    print("Indices:", result)