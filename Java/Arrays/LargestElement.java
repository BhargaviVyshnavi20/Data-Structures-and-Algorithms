/*
 * Problem: Largest in Array
 * Link: https://www.geeksforgeeks.org/problems/largest-element-in-array4009/1
 * Time Complexity: O(n)
 * Space Complexity: O(1)
 *
 * Approach:
 * Initialize max with the first element.
 * Traverse the array and update max whenever a larger element is found.
 */

class LargestElement {
    public static int largest(int[] arr) {
        int max = arr[0];

        for (int i = 1; i < arr.length; i++) {
            if (max < arr[i]) {
                max = arr[i];
            }
        }

        return max;
    }

    public static void main(String[] args) {
        int arr[] = {9, 4, 15, 3, 25, 2, 6};

        System.out.println("Array: " + java.util.Arrays.toString(arr));
        System.out.println("Largest Element: " + largest(arr));
    }
}