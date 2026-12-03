class Solution(object):
    def removeElement(self, nums, val):
        if len(nums)==0:
            return 0
        for i in range(len(nums)-1,-1,-1):
            if nums[i]==val:
                nums.remove(nums[i])
        return len(nums)