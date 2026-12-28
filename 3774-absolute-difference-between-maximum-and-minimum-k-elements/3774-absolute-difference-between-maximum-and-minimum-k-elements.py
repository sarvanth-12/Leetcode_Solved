class Solution(object):
    def absDifference(self, nums, k):
        nums.sort()
        s=sum(nums[:k])
        o=sum(nums[-k:])
        return abs(s-o)
        