class Solution(object):
    def concatWithReverse(self, nums):
        r=[]
        for i in range(len(nums)-1,-1,-1):
            r.append(nums[i])
        f=nums+r
        return f

        