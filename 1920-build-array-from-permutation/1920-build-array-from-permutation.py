class Solution(object):
    def buildArray(self, nums):
        m=[]
        for i in range(len(nums)):
            m.append(nums[nums[i]])
        return m
