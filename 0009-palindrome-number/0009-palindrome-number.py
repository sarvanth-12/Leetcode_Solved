class Solution(object):
    def isPalindrome(self, x):
        m=str(x)
        r=m[::-1]
        if m==r:
            return True
        else:
            return False