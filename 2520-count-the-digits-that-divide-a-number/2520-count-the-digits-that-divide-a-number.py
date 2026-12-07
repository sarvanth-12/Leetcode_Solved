class Solution(object):
    def countDigits(self, num):
        n=str(num)
        c=0
        for i in n:
            m=int(i)
            if num%m==0:
                c+=1
        return c


        