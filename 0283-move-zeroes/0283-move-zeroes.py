class Solution(object):
    def moveZeroes(self, nums):
        t=0
        for i in range(len(nums)):
            if nums[i]!=0:
                nums[t],nums[i]=nums[i],nums[t]
                t+=1
        return nums

        