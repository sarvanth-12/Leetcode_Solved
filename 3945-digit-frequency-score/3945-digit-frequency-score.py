class Solution(object):
    def digitFrequencyScore(self, n):
        s=0
        m=str(n)
        a=[]
        for i in m:
            if i not in a:
                a.append(i)
                s+=int(i)*int(m.count(i))
        return s       