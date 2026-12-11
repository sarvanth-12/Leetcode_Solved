class Solution(object):
    def separateDigits(self, nums):
        nums="".join(map(str,nums))
        a=[]
        for i in nums:
            a.append(int(i))
        return a