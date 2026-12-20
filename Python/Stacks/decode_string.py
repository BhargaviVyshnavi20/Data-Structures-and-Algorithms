
# Problem Link: https://leetcode.com/problems/decode-string/
# Time Complexity: O(N + L)
# Space Complexity: O(N + L)
# N = Encoded string length, L = Decoded string length

# Approach:
# Use two stacks to store repetition counts and previous strings.
# When ']' is encountered, repeat the current string and append it
# to the previous string to construct the decoded result.

class Solution:
    def decodeString(self, s: str) -> str:

        cnt = []
        str_stack = []

        curr = []
        k = 0

        for ch in s:

            if ch.isdigit():
                k = k * 10 + int(ch)

            elif ch == '[':
                cnt.append(k)
                str_stack.append(curr)

                curr = []
                k = 0

            elif ch == ']':
                repeat = cnt.pop()
                prev = str_stack.pop()

                prev.extend(curr * repeat)

                curr = prev

            else:
                curr.append(ch)

        return ''.join(curr)
