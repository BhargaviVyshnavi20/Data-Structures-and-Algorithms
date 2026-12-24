# Problem: Top K Frequent Elements
# Problem Link: https://leetcode.com/problems/top-k-frequent-elements/
# Approach: Count element frequencies using a hash map and use buckets
# to find the K most frequent elements.
# Time Complexity: O(n)
# Space Complexity: O(n)

class TopKFrequentElements:
    def top_k_frequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        buckets = [[] for _ in range(len(nums) + 1)]

        for num, count in freq.items():
            buckets[count].append(num)

        result = []

        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                result.append(num)

                if len(result) == k:
                    return result

        return result


if __name__ == "__main__":
    nums = [1, 1, 1, 2, 2, 3]
    k = 2

    solution = TopKFrequentElements()
    result = solution.top_k_frequent(nums, k)

    print("Top K Frequent Elements:", result)