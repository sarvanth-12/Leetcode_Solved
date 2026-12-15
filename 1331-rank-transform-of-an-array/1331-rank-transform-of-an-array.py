class Solution(object):
    def arrayRankTransform(self, arr):
        m=sorted(set(arr))
        d={}
        for i in range(len(m)):
            d[m[i]]=i+1
        r=[]
        for i in arr:
            r.append(d[i])
        return r




            