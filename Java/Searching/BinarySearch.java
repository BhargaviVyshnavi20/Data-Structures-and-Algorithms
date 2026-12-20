
/*
 * Problem: Binary Search
 * Platform: LeetCode
 * Link: https://leetcode.com/problems/binary-search/description/
 *
 * Time Complexity:
 * Best Case: O(1)
 * Average/Worst Case: O(log n)
 *
 * Auxiliary Space Complexity: O(1)
 *
 * Approach:
 * Use two pointers, low and high, to represent the search range.
 * Calculate the middle index and compare the middle element with
 * the target. Reduce the search range by half in each iteration.
 * Return the index if found; otherwise, return -1.
 */

public class BinarySearch {

    static int search(int[] arr, int target) {
        int low = 0;
        int high = arr.length - 1;

        while (low <= high) {
            int mid = low + (high - low) / 2;

            if (arr[mid] == target) {
                return mid;
            } else if (arr[mid] < target) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }

        return -1;
    }

    public static void main(String[] args) {
        int[] arr = {-5, -4, 5, 6, 8, 9, 20, 52, 63, 90};
        int target = 20;

        int index = search(arr, target);

        System.out.println("Element found at: " + index);
    }
}
