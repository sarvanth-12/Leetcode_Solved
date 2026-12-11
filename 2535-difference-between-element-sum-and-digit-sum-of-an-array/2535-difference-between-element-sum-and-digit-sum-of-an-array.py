class Solution(object):
    def differenceOfSum(self, nums):
        k=sum(nums)
        l="".join(map(str,nums))
        q=0
        for i in l:
            q+=int(i)
        return abs(q-k)
        