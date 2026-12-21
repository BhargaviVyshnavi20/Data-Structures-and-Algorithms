
/*
 * Problem: Floor in a Sorted Array
 * Problem Link: https://www.geeksforgeeks.org/problems/floor-in-a-sorted-array-1587115620/1
 *
 * Time Complexity: O(log n)
 * Space Complexity: O(1)
 *
 * Approach:
 * Apply binary search to find the rightmost element
 * that is less than or equal to the given target.
 * Store the candidate index and continue searching right.
 */

public class FloorInSortedArray {

    public int findFloor(int[] arr, int x) {
        if (arr == null || arr.length == 0) {
            return -1;
        }

        int start = 0;
        int end = arr.length - 1;
        int ans = -1;

        while (start <= end) {
            int mid = start + (end - start) / 2;

            if (arr[mid] <= x) {
                ans = mid;
                start = mid + 1;
            } else {
                end = mid - 1;
            }
        }

        return ans;
    }

    public static void main(String[] args) {
        FloorInSortedArray sol = new FloorInSortedArray();

        int[] arr = {
            4, 4, 5, 5, 6, 6, 7, 8, 9, 10,
            12, 12, 13, 16, 16, 17, 17, 18, 18, 20
        };

        int x = 16;

        int result = sol.findFloor(arr, x);

        System.out.println("Input array: " + java.util.Arrays.toString(arr));
        System.out.println("Target: " + x);
        System.out.println("Floor index: " + result);
        if (result != -1) {
            System.out.println("Floor value: " + arr[result]);
        }
    }
}
