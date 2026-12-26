class Solution(object):
    def findLucky(self, arr):
        k=[]
        for i in arr:
            if arr.count(i)==i:
                k.append(i)
        if k:
            return max(k)
        else:
            return -1