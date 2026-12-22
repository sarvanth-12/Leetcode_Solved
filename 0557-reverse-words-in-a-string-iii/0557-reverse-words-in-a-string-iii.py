class Solution(object):
    def reverseWords(self, s):
        k=s.split()
        l=[]
        for i in k:
            m=i[::-1]
            l.append(m)
        return " ".join(l)