class Solution(object):
    def sortArrayByParity(self, nums):
        o=[]
        e=[]
        for i in range(len(nums)):
            if nums[i]%2==0:
                e.append(nums[i])
            else:
                o.append(nums[i])
        return e+o

        