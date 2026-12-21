/*
 * Problem: Order-Agnostic Binary Search
 * Platform: Custom DSA implementation
 *
 * Time Complexity:
 * Best Case: O(1)
 * Average/Worst Case: O(log n)
 *
 * Auxiliary Space Complexity: O(1)
 *
 * Approach:
 * First determine whether the array is sorted in ascending
 * or descending order. Apply binary search accordingly,
 * eliminating half of the search range in every iteration.
 */



public class OrderAgnosticBinarySearch {
    static int search(int[] arr, int target) {
        if (arr == null || arr.length == 0) {
            return -1;
        }

        int low = 0;
        int high = arr.length - 1;
        boolean isAsc = arr[low] < arr[high];

        while (low <= high) {
            int mid = low + (high - low) / 2;

            if (arr[mid] == target) {
                return mid;
            }

            if (isAsc) {
                if (arr[mid] < target) {
                    low = mid + 1;
                } else {
                    high = mid - 1;
                }
            } else {
                if (arr[mid] > target) {
                    low = mid + 1;
                } else {
                    high = mid - 1;
                }
            }
        }

        return -1;
    }

    public static void main(String[] args) {
        int[] arr = {90, 63, 52, 20, 9, 8, 6, 5, -4, -5};
        int target = 20;

        int index = search(arr, target);
        System.out.println("Element found at: " + index);
    }
}