
/*
Problem: Reverse a String
Link: https://www.geeksforgeeks.org/problems/reverse-a-string/1

Time Complexity: O(n)
Auxiliary Space Complexity: O(n)

Approach:
1. Convert the input string into a character array.
2. Initialize two pointers at the beginning and end.
3. Swap the characters at both pointers.
4. Move the pointers towards the center.
5. Convert the character array back into a string.
*/

class ReverseString {

    public static String reverseString(String s) {
        char[] ch = s.toCharArray();

        int l = 0;
        int r = ch.length - 1;

        while (l < r) {
            char temp = ch[l];
            ch[l] = ch[r];
            ch[r] = temp;

            l++;
            r--;
        }

        return new String(ch);
    }

    public static void main(String[] args) {
        String str = "GeeksforGeeks";

        System.out.println("Original String: " + str);
        System.out.println("Reversed String: " + reverseString(str));
    }
}
