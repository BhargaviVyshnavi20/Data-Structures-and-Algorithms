
/*
Problem: Reverse String with Spaces Intact
Link: https://www.geeksforgeeks.org/problems/reverse-a-string-with-spaces-intact5213/1

Time Complexity: O(n)
Auxiliary Space Complexity: O(n)

Approach:
1. Convert the string into a character array.
2. Use two pointers at the beginning and end.
3. Skip spaces while keeping their positions unchanged.
4. Swap non-space characters and move both pointers inward.
*/

class ReverseStringWithSpaces {

    String reverses(String s) {
        char[] ch = s.toCharArray();

        int l = 0;
        int r = ch.length - 1;

        while (l < r) {
            if (ch[l] == ' ') {
                l++;
            } else if (ch[r] == ' ') {
                r--;
            } else {
                char temp = ch[l];
                ch[l] = ch[r];
                ch[r] = temp;

                l++;
                r--;
            }
        }

        return new String(ch);
    }

    public static void main(String[] args) {
        ReverseStringWithSpaces obj = new ReverseStringWithSpaces();

        String str = "I Love Java";

        System.out.println("Original String: " + str);
        System.out.println("Reversed String: " + obj.reverses(str));
    }
}
