class Solution(object):
    def halvesAreAlike(self, s):
        m="AEIOUaeiou"
        q=0
        w=0
        l=len(s)//2
        a1=s[:l]
        a2=s[l:]
        for i in range(l):
            if a1[i] in m:
                q+=1
            if a2[i] in m:
                w+=1
        if q==w:
            return True
        else:
            return False
