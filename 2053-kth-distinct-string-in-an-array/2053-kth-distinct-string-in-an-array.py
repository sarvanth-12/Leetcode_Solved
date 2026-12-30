class Solution(object):
    def kthDistinct(self, arr, k):
        r=[]
        for i in arr:
            if arr.count(i)==1:
                r.append(i)
        s=""
        if len(r)>=k:
            s=r[k-1]
        return s
        