
/*
 * Problem: Find First and Last Occurrence of an Element
 * Problem Link: https://www.geeksforgeeks.org/dsa/find-first-and-last-occurrence-of-an-element-in-a-sorted-array/
 *
 * Time Complexity: O(log n)
 * Space Complexity: O(1)
 *
 * Approach:
 * Use binary search twice to find the first and last positions.
 * Search left after finding the first occurrence and right
 * after finding the last occurrence.
 */

public class FirstAndLastOccurrence {

    private int first(int[] arr, int low, int high, int x) {
        int ans = -1;

        while (low <= high) {
            int mid = low + (high - low) / 2;

            if (arr[mid] == x) {
                ans = mid;
                high = mid - 1;
            } else if (arr[mid] < x) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return ans;
    }

    private int last(int[] arr, int low, int high, int x) {
        int ans = -1;

        while (low <= high) {
            int mid = low + (high - low) / 2;

            if (arr[mid] == x) {
                ans = mid;
                low = mid + 1;
            } else if (arr[mid] < x) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return ans;
    }

    public int[] find(int[] arr, int x) {
        if (arr == null || arr.length == 0) {
            return new int[]{-1, -1};
        }

        int firstPos = first(arr, 0, arr.length - 1, x);

        if (firstPos == -1) {
            return new int[]{-1, -1};
        }

        int lastPos = last(arr, 0, arr.length - 1, x);

        return new int[]{firstPos, lastPos};
    }
}
