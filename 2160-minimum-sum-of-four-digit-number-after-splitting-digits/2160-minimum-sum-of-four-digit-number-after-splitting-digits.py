class Solution(object):
    def minimumSum(self, num):
        k=sorted(str(num))
        f=int(k[0]+k[2])
        r=int(k[1]+k[3])
        return f+r
        

        