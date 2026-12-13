class Solution(object):
    def sortedSquares(self, nums):
        k=[]
        for i in nums:
            k.append(i**2)
        k.sort()
        return k

        