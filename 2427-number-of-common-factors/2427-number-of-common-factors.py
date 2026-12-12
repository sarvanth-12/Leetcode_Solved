class Solution(object):
    def commonFactors(self, a, b):
        c=0
        if a==1 and b==1:
            return 1
        else:
            for i in range(1,a*b,1):
                if a%i==0 and b%i==0:
                    c+=1
        return c

        