class Solution(object):
    def reverseWords(self, s):
        k=s.split()
        t=[]
        for i in range(len(k)-1,-1,-1):
            t.append(k[i])
        return " ".join(t)

        