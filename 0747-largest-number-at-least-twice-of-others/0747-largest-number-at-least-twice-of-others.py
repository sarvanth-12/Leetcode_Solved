class Solution(object):
    def dominantIndex(self, nums):
        k=sorted(nums)
        for i in range(len(k)-1):
            if k[-1]<k[i]*2:
                return -1
        return nums.index(max(nums))