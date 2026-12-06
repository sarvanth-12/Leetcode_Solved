class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        k=[]
        for i in range(len(nums)):
            c=0
            for j in range(len(nums)):
                if nums[i]>nums[j]:
                    c+=1
            k.append(c)
        return k

        