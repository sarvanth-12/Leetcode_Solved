class Solution(object):
    def findDuplicates(self, nums):
        d={}
        q=[]
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for i in d:
            if d[i]==2:
                q.append(i)
        return q