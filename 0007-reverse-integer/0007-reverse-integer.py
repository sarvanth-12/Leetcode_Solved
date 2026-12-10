class Solution(object):
    def reverse(self, x):
        n=1
        s=0
        if x<0:
            n=n*-1
        x=abs(x)
        while x>=1:
            m=x%10
            if s>(2**31)//10:
                return 0
            s=(s*10)+m
            x=x//10
            
        k=n*s
        return k
