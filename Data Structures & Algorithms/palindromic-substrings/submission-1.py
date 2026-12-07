class Solution:
    def countSubstrings(self, s: str) -> int:
        
        # given a string `s` return the number of substrings within `s` that are palindromes.
        # a palindrome is a string that reads the same forward and backward

        """
        Input: s = "abc"
        Output: 3
        Explanation: "a" , "b", "c"
        """

        """
        Input: s = "aaa"
        Output: 6
        Explanation: "a", "a", "a", "aa", "aa", "aaa". 
        """

        # different substrings are counted as different palindromes even if the string contents are the same.
        # iterate on each character in the string:
        # append next letter until string stops being a palindrome?
        # by append I mean: check if next char is equal to left most char in substring
        # if so add

        def extend (l,r):
            counter = 0
            while ((0 <= l <= len(s) - 1) and ((0 <= r <= len(s) - 1))) and (s[l] == s[r]):
                counter += 1
                l -= 1
                r += 1
            return counter    

        count = 0
        for i in range(len(s)):
            count += 1
            count += extend(i-1,i+1)
            count += extend(i,i+1)
        return count

             
        



        