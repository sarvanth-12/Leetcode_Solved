class Solution(object):
    def findMissingElements(self, nums):
        m=min(nums)
        ma=max(nums)
        k=[]
        for i in range(m,ma):
            if i not in nums:
                k.append(i)
        return k
        