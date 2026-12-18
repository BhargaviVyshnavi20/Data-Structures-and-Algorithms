
/*
Problem: Richest Customer Wealth
Link: https://leetcode.com/problems/richest-customer-wealth/

Time Complexity: O(n * m)
Auxiliary Space Complexity: O(1)

Approach:
1. Traverse each customer's bank accounts.
2. Calculate the total wealth of each customer.
3. Compare the total with the maximum wealth.
4. Update the maximum wealth when a larger sum is found.
5. Return the maximum wealth.
*/

class RichestCustomerWealth {

    public int maximumWealth(int[][] accounts) {
        int n = accounts.length;
        int m = accounts[0].length;

        int max = 0;

        for (int i = 0; i < n; i++) {
            int sum = 0;

            for (int j = 0; j < m; j++) {
                sum = sum + accounts[i][j];
            }

            if (sum > max) {
                max = sum;
            }
        }

        return max;
    }

    public static void main(String[] args) {
        RichestCustomerWealth obj = new RichestCustomerWealth();

        int[][] accounts = {
            {1, 2, 3},
            {3, 2, 1}
        };

        System.out.println("Maximum Wealth: " + obj.maximumWealth(accounts));
    }
}
