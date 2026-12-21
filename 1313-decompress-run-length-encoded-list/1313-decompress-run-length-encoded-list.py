class Solution(object):
    def decompressRLElist(self, nums):
        k=[]
        for i in range(0,len(nums)-1,2):
            for j in range(nums[i]):
                k.append(nums[i+1])
        return k