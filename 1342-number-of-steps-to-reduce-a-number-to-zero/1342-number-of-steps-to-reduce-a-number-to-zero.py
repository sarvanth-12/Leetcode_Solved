class Solution(object):
    def numberOfSteps(self, num):
        c=0
        n=num
        while(n>0):
            if n%2==0:
                n=n/2
                c+=1
            else:
                n=n-1
                c+=1
        return c
        