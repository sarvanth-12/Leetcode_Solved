class Solution(object):
    def mirrorDistance(self, n):
        q=str(n)
        m=q[::-1]
        k=abs(n-int(m))
        return k
        