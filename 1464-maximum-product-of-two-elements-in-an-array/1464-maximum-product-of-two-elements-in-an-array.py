class Solution(object):
    def maxProduct(self, nums):
        nums.sort()
        a=nums.pop()
        b=nums.pop()
        return (a-1)*(b-1)
        