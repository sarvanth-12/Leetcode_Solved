class Solution(object):
    def arrayChange(self, nums, p):
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for a,b in p:
            i=d.pop(a)
            nums[i]=b
            d[b]=i
        return nums


                