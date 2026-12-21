class Solution(object):
    def stableMountains(self, h, t):
        q=[]
        for i in range(1,len(h)):
            if h[i-1]>t:
                q.append(i)
        return q

        