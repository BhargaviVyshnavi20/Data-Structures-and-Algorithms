
# Problem Link: https://leetcode.com/problems/string-compression/
# Time Complexity: O(N)
# Space Complexity: O(1)

# Approach:
# Use two pointers: start to identify consecutive characters
# and write to overwrite the array with compressed characters.
# Write the character followed by its frequency when count > 1.

class Solution:
    def compress(self, chars: list[str]) -> int:

        start = 0
        write = 0
        n = len(chars)

        while start < n:
            ch = chars[start]
            cnt = 0

            while start < n and chars[start] == ch:
                start += 1
                cnt += 1

            chars[write] = ch
            write += 1

            if cnt > 1:
                for ch1 in str(cnt):
                    chars[write] = ch1
                    write += 1

        return write
