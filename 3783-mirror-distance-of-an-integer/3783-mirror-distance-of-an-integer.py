class Solution(object):
    def mirrorDistance(self, n):
        q=int(str(n)[::-1])
        k=abs(n-q)
        return k
        