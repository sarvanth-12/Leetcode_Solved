class Solution(object):
    def alternateDigitSum(self, n):
        m=str(n)
        e=0
        o=0
        for i in range(0,len(m)):
            if i%2==0:
                e+=int(m[i])
            else:
                o+=int(m[i])
        return e-o