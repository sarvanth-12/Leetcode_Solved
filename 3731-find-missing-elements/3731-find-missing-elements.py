class Solution(object):
    def findMissingElements(self, nums):
        k=[]
        for i in range(min(nums),max(nums)):
            if i not in nums:
                k.append(i)
        return k
        