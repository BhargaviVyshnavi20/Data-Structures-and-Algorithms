/*
 * Problem: Sum of Array
 * Link: https://www.geeksforgeeks.org/problems/sum-all-array-elements/1
 * Time Complexity: O(n)
 * Space Complexity: O(1)
 *
 * Approach:
 * Traverse the array and add every element to sum.
 * Return the final sum.
 */

class ArraySum {
    public int arraySum(int arr[]) {
        int sum = 0;

        for (int i = 0; i < arr.length; i++) {
            sum += arr[i];
        }

        return sum;
    }

    public static void main(String[] args) {
        int arr[] = {10, 20, 30, 40, 50};

        ArraySum obj = new ArraySum();

        System.out.println("Array: " + java.util.Arrays.toString(arr));
        System.out.println("Array Sum: " + obj.arraySum(arr));
    }
}