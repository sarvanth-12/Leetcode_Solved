class Solution(object):
    def alternatingSum(self, nums):
        o=0
        e=0
        for i in range(0,len(nums)):
            if i%2==0:
                e+=nums[i]
            else:
                o+=nums[i]
        return e-o

        