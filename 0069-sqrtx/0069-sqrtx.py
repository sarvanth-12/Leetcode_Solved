class Solution(object):
    def mySqrt(self, n):
        i=0
        while i*i<=n:
            i+=1
        return i-1