class Solution(object):
    def areOccurrencesEqual(self, s):
        k=[]
        for i in s:
            k.append(s.count(i))
        s=min(k)
        m=max(k)
        if s==m:
            return True
        else:
            return False
