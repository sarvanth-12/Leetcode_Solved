class Solution(object):
    def runningSum(self, nums):
        m=1
        k=[]
        while(m<=len(nums)):
            s=0
            for i in range(0,m,1):
                s+=nums[i]
            k.append(s)
            m+=1
        return k
                
