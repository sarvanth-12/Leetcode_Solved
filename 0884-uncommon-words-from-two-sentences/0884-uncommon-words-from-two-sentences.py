class Solution(object):
    def uncommonFromSentences(self, s1, s2):
        a=s1+" "+s2
        k=[]
        a=a.split()
        for i in a:
            if a.count(i)==1:
                k.append(i)
        return k