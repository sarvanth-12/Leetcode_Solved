class Solution(object):
    def getSneakyNumbers(self, nums):
        k=[]
        for i in nums:
            if nums.count(i)==2 and i not in k:
                k.append(i)
        return k
        