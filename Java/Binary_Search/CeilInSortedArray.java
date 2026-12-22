
/*
 * Problem: Ceil in a Sorted Array
 * Problem Link: https://www.geeksforgeeks.org/problems/ceil-in-a-sorted-array/1
 *
 * Time Complexity: O(log n)
 * Space Complexity: O(1)
 *
 * Approach:
 * Apply binary search to find the leftmost element
 * that is greater than or equal to the given target.
 * Store the candidate index and continue searching left.
 */

public class CeilInSortedArray {

    public int findCeil(int[] arr, int x) {
        if (arr == null || arr.length == 0) {
            return -1;
        }

        int start = 0;
        int end = arr.length - 1;
        int ans = -1;

        while (start <= end) {
            int mid = start + (end - start) / 2;

            if (arr[mid] >= x) {
                ans = mid;
                end = mid - 1;
            } else {
                start = mid + 1;
            }
        }

        return ans;
    }

    public static void main(String[] args) {
        CeilInSortedArray sol = new CeilInSortedArray();

        int[] arr = {
            4, 4, 5, 5, 6, 6, 7, 8, 9, 10,
            12, 12, 13, 16, 16, 17, 17, 18, 18, 20
        };

        int x = 15;

        int result = sol.findCeil(arr, x);

        System.out.println("Input array: " + java.util.Arrays.toString(arr));
        System.out.println("Target: " + x);
        System.out.println("Ceil index: " + result);

        if (result != -1) {
            System.out.println("Ceil value: " + arr[result]);
        }
    }
}
