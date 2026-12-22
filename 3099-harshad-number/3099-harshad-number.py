class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        n=str(x)
        s=0
        for i in n:
            s+=int(i)
        if x%s==0:
            return s
        else:
            return -1
        