class Solution:
    def isPalindrome(self, s: str) -> bool:

        res = []

        for char in s:
            if char.isalnum():
                res.append(char)

        
        s1 = "".join(res)
        
        s2 = "".join(res[::-1])

        s1, s2 = s1.lower(), s2.lower()

        print(s1, s2)
        
        return s1 == s2

        