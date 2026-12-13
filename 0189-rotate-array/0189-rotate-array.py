class Solution(object):
    def rotate(self, nums, k):
        i=0
        k=k%len(nums)
        nums[:]=nums[-k:]+nums[:-k]
        return nums

        