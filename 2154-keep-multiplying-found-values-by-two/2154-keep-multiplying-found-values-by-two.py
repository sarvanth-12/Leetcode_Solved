class Solution(object):
    def findFinalValue(self, nums, o):
        while o in nums:
            o=o*2
        return o