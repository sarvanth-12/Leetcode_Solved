class Solution(object):
    def checkGoodInteger(self, n):
        n=str(n)
        ds=0
        ss=0
        s=[]
        d=[]
        for i in range(len(n)):
            k=int(n[i])
            ds+=k
            ss+=k**2
        if ss-ds>=50:
            return True
        else:
            return False
            
        