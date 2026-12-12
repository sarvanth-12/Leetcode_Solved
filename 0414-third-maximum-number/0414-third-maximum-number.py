class Solution(object):
    def thirdMax(self, nums):
        nums.sort(reverse=True)
        n=[]
        for i in nums:
            if i not in n:
                n.append(i)
        if len(n)<3:
            return max(n)
        else:
            return n[2]

        