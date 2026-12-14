class Solution(object):
    def createTargetArray(self, n, ind):
        l=[]
        for i in range(len(n)):
                l.insert(ind[i],n[i])
        return l
        