class Solution(object):
    def sortSentence(self, s):
        d={}
        k=s.split()
        t=""
        for i in range(len(k)):
            d[k[i]]=k[i][-1]
        q=" ".join(sorted(d,key=d.get))
        for i in range(len(q)):
            if q[i]>="1" and q[i]<="9":
                continue
            else:
                t+=q[i]
        return t
        