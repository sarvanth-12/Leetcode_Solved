class Solution(object):
    def canPlaceFlowers(self, f, n):
        for i in range(len(f)):
            if f[i]==0:
                l=(i==0) or f[i-1]==0
                r=i==len(f)-1 or f[i+1]==0
                if l and r:
                    n-=1
                    f[i]=1
        if n<=0:
            return True
        else:
            return False