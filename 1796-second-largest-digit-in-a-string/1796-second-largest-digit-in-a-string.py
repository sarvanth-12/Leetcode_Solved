class Solution(object):
    def secondHighest(self, s):
        n=set()
        for i in s:
            if i>="0" and i<="9":
                n.add(int(i))
        m=sorted(n,reverse=True)
        if len(m)>=2:
            return m[1]
        else:
            return -1