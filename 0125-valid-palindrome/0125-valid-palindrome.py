class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        a = ""
        for i in s:
            if i.isalnum():
                a = a + i
        return a == a[::-1]        