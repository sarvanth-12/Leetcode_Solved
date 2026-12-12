class Solution(object):
    def findDisappearedNumbers(self, nums):
        k=set(nums)
        n=[]
        for i in range(1,len(nums)+1):
            if i not in k:
                n.append(i)
        return n