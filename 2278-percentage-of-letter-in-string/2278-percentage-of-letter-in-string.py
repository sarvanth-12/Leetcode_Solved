class Solution(object):
    def percentageLetter(self, s, l):
        k=s.count(l)
        r=len(s)
        l=(k*100)/r
        return l