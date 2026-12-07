class Solution(object):
    def subtractProductAndSum(self, n):
        n=str(n)
        mu=1
        a=0
        for i in range(len(n)):
            m=n[i]
            mu*=int(m)
            a+=int(m)
        return mu-a


        