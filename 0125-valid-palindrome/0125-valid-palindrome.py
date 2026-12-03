class Solution(object):
    def isPalindrome(self, s):
        q=""
        s=s.lower()
        for i in range(len(s)):
            if s[i].isalpha() or s[i].isnumeric():
                q+=s[i]
        m=q[::-1]
        if q==m:
            return True
        else:
            return False