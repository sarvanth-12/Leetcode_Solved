class Solution(object):
    def addToArrayForm(self, num, k):
        q="".join(map(str,num))
        o=[]
        s=int(q)+k
        p=str(s)
        for i in p:
            o.append(int(i))

        return o