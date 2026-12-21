
/*
Problem: Palindrome String
Link: https://www.geeksforgeeks.org/problems/palindrome-string0817/1

Time Complexity: O(n)
Auxiliary Space Complexity: O(1)

Approach:
1. Initialize two pointers, one at the beginning and one at the end.
2. Compare the characters at both pointers.
3. If they are different, return false.
4. Otherwise, move both pointers towards the center.
5. If all characters match, return true.
*/

class Palindrome {

    boolean isPalindrome(String s) {
        int l = 0;
        int r = s.length() - 1;

        while (l < r) {
            if (s.charAt(l) != s.charAt(r)) {
                return false;
            }

            l++;
            r--;
        }

        return true;
    }

    public static void main(String[] args) {
        Palindrome obj = new Palindrome();

        String str = "madam";

        System.out.println("Original String: " + str);
        System.out.println("Is Palindrome: " + obj.isPalindrome(str));
    }
}
