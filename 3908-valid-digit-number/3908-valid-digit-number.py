class Solution(object):
    def validDigit(self, n, x):
        n=str(n)
        if n[0]==str(x):
            return False
        if str(x) not in n:
            return False
        return True
        