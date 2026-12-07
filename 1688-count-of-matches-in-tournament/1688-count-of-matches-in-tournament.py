class Solution(object):
    def numberOfMatches(self, n):
        c=0
        while(n>1):
            m=n//2
            c+=m
            n=n-m
        return c





        